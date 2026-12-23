"""Aceptación de temas con Chrome local y Python estándar; sin dependencias del sitio."""
import base64
import datetime
import json
import pathlib
import subprocess
import tempfile
import time
import urllib.request

from verificar import CDP, ROOT, CHROME
from pruebas_completas import SUITE


CONTRAST = r"""(() => {
  const rgb = value => (value.match(/[\d.]+/g) || []).map(Number);
  const luminance = color => color.slice(0, 3).map(v => {
    v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4;
  }).reduce((sum, v, i) => sum + v * [.2126, .7152, .0722][i], 0);
  const background = element => {
    const layers = [];
    for (let node = element; node; node = node.parentElement) layers.push(rgb(getComputedStyle(node).backgroundColor));
    return layers.reverse().reduce((base, color) => {
      const alpha = color.length === 4 ? color[3] : 1;
      return base.map((value, i) => (color[i] || 0) * alpha + value * (1 - alpha));
    }, [255, 255, 255]);
  };
  const ratio = (a, b) => { const x = luminance(a), y = luminance(b); return (Math.max(x,y)+.05)/(Math.min(x,y)+.05); };
  const selectors = ['body','h1','.hero h1 span','.hero-subtitle','.hero-description','nav a',
    'nav a[aria-current]','.theme-toggle','.primary','.secondary','.eyebrow','.live-pill',
    '.floating-card','.floating-card small','.panel','.panel p','.tint-lavender p',
    '.tag','.lavender','.peach','.example p','.fake-message>span','.fake-message code',
    '.action-section','.action-section p','.steps summary','.help-note .button',
    '.activity-intro p','.answer-option','.option-letter','button.correct','button.incorrect',
    '.feedback.error','.feedback.success','.feedback>p','.learning-tip','.learning-tip p',
    '.learning-tip a','.checklist-status','.authors li span','thead th','td','.site-footer p'];
  const rows = selectors.flatMap(selector => [...document.querySelectorAll(selector)].map(element => ({
    selector, ratio: ratio(rgb(getComputedStyle(element).color), background(element))
  })));
  const button = document.querySelector('#theme-toggle');
  button.focus({preventScroll: true});
  const focusRatio = ratio(rgb(getComputedStyle(button).outlineColor), background(button));
  return {minimum: Math.min(...rows.map(row => row.ratio)), failures: rows.filter(row => row.ratio < 4.5), focusRatio};
})()"""


def main():
    profile = tempfile.TemporaryDirectory(prefix='dolores-temas-')
    process = None
    client = None
    report = {'fecha': datetime.datetime.now().astimezone().isoformat(), 'casos': [], 'contraste': {}}

    def check(name, condition, detail=None):
        report['casos'].append({'prueba': name, 'correcto': bool(condition), 'detalle': detail})
        if not condition:
            raise AssertionError(name + ': ' + str(detail))

    try:
        process = subprocess.Popen([str(CHROME), '--headless=new', '--disable-gpu', '--no-first-run',
                                    '--no-default-browser-check', '--remote-debugging-port=0',
                                    f'--user-data-dir={profile.name}', 'about:blank'],
                                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                   creationflags=subprocess.CREATE_NO_WINDOW)
        portfile = pathlib.Path(profile.name) / 'DevToolsActivePort'
        for _ in range(100):
            if portfile.exists():
                break
            time.sleep(.1)
        port = int(portfile.read_text().splitlines()[0])
        with urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list') as response:
            tab = next(t for t in json.load(response) if t['type'] == 'page')
        client = CDP(port, '/' + tab['webSocketDebuggerUrl'].split('/', 3)[3])
        for method in ['Runtime.enable', 'Log.enable', 'Network.enable', 'Page.enable']:
            client.call(method)
        report['navegador'] = client.call('Browser.getVersion')['product']
        report['entorno'] = 'Windows; file://; red desactivada; tamaños móviles emulados'
        client.call('Network.emulateNetworkConditions', {'offline': True, 'latency': 0, 'downloadThroughput': 0, 'uploadThroughput': 0})

        def load(js=True):
            client.call('Emulation.setScriptExecutionDisabled', {'value': not js})
            client.call('Page.navigate', {'url': (ROOT / 'index.html').as_uri()})
            for _ in range(100):
                if client.js("document.readyState === 'complete' && " + ("document.querySelectorAll('#quiz-options button').length===3" if js else "!!document.querySelector('#theme-toggle')")):
                    break
                time.sleep(.05)

        def size(width):
            client.call('Emulation.setDeviceMetricsOverride', {'width': width, 'height': 1000, 'deviceScaleFactor': 1, 'mobile': False})

        def key(name, code):
            for event in ['keyDown', 'keyUp']:
                params = {'type': event, 'key': name, 'code': 'Space' if name == ' ' else name, 'windowsVirtualKeyCode': code}
                if event == 'keyDown':
                    params['text'] = '\r' if name == 'Enter' else name
                client.call('Input.dispatchKeyEvent', params)

        def dark():
            client.js("if(document.querySelector('#theme-toggle').getAttribute('aria-pressed')==='false')document.querySelector('#theme-toggle').click()")

        def capture(name):
            time.sleep(.8)
            shot = client.call('Page.captureScreenshot', {'format': 'png', 'captureBeyondViewport': False})
            (ROOT / 'verificacion' / name).write_bytes(base64.b64decode(shot['data']))

        size(1440)
        load()
        check('Tema claro inicial y botón accesible', client.js("getComputedStyle(document.documentElement).colorScheme==='light' && !document.querySelector('#theme-toggle').hidden && document.querySelector('#theme-toggle').getAttribute('aria-pressed')==='false' && document.querySelector('#theme-toggle').getAttribute('aria-label')==='Tema oscuro'"))
        rect = client.js("(()=>{const r=document.querySelector('#theme-toggle').getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2};})()")
        for event in ['mousePressed', 'mouseReleased']:
            client.call('Input.dispatchMouseEvent', {'type': event, 'button': 'left', 'clickCount': 1, **rect})
        check('Ratón activa oscuro', client.js("document.documentElement.dataset.theme==='dark' && document.querySelector('#theme-toggle').getAttribute('aria-pressed')==='true'"))
        client.js("document.querySelector('#theme-toggle').focus()")
        key('Enter', 13)
        check('Enter restaura claro y conserva foco', client.js("document.documentElement.dataset.theme==='light' && document.activeElement.id==='theme-toggle' && document.activeElement.getAttribute('aria-pressed')==='false'"))
        key(' ', 32)
        check('Espacio activa oscuro y conserva nombre/foco', client.js("document.documentElement.dataset.theme==='dark' && document.activeElement.id==='theme-toggle' && document.activeElement.getAttribute('aria-pressed')==='true' && document.activeElement.getAttribute('aria-label')==='Tema oscuro'"))

        for theme in ['light', 'dark']:
            client.js(f"document.documentElement.dataset.theme='{theme}';document.querySelector('#theme-toggle').setAttribute('aria-pressed','{str(theme == 'dark').lower()}')")
            for width in [320, 390, 768, 1024, 1440]:
                size(width)
                time.sleep(.1)
                geometry = client.js("(()=>{const t=document.querySelector('#theme-toggle').getBoundingClientRect(),a=document.querySelector('.header-actions').getBoundingClientRect(),b=document.querySelector('.site-header .brand').getBoundingClientRect();return {ok:document.documentElement.scrollWidth<=innerWidth && t.width>=44 && t.height>=44 && b.right<=a.left && a.right<=innerWidth,width:innerWidth,scroll:document.documentElement.scrollWidth,button:t.toJSON(),actions:a.toJSON(),brand:b.toJSON()};})()")
                check(f'{theme}: controles sin solapamiento ni desbordamiento a {width}px', geometry['ok'], geometry)
                if width == 390:
                    check(f'{theme}: menú móvil funcional', client.js("(()=>{const b=document.querySelector('.menu-toggle');b.click();const open=b.getAttribute('aria-expanded')==='true';document.querySelector('#menu a[href=\"#actuar\"]').click();return open&&b.getAttribute('aria-expanded')==='false';})()"))
            result = client.js(SUITE)
            check(f'{theme}: regresión de todas las opciones y resultados de actividades', all(row['correcto'] for row in result['casos']), {'casos': len(result['casos']), 'fallos': [row for row in result['casos'] if not row['correcto']]})
            client.js("document.querySelector('#quiz-options button').click();document.querySelectorAll('#tf-options button')[1].click();document.querySelectorAll('#risk-options button')[1].click()")
            contrast = client.js(CONTRAST)
            report['contraste'][theme] = contrast
            check(f'{theme}: contraste de textos y foco', not contrast['failures'] and contrast['focusRatio'] >= 3, contrast)
            load()

        dark()
        check('Cambiar tema conserva actividades, listas, detalles y navegación', client.js(r"""(() => {
          const q=s=>document.querySelector(s);
          q('#quiz-options button').click();q('#tf-options button').click();q('#risk-options button').click();
          document.querySelectorAll('[data-checklist] input').forEach(b=>b.click());q('#delitos details').open=true;
          const state=()=>JSON.stringify({activities:['quiz','tf','risk'].map(p=>[q(`#${p}-question`).textContent,q(`#${p}-feedback`).textContent,[...q(`#${p}-options`).children].map(b=>b.disabled)]),score:q('#quiz-score').textContent,progress:q('#quiz-progress').value,lists:[...document.querySelectorAll('[data-checklist] input')].map(b=>b.checked),detail:q('#delitos details').open});
          const before=state();q('#theme-toggle').click();q('#theme-toggle').click();q('#menu a[href="#recursos"]').click();
          return before===state()&&document.documentElement.dataset.theme==='dark'&&location.hash==='#recursos';
        })()"""))
        size(1440)
        client.js("document.documentElement.style.scrollBehavior='auto'")
        client.js("window.scrollTo(0,0)")
        capture('tema-oscuro-1440.png')
        size(390)
        client.js("window.scrollTo(0,0)")
        capture('tema-oscuro-390.png')
        size(1440)
        client.js("document.querySelector('#quiz').scrollIntoView()")
        capture('tema-oscuro-actividades.png')
        for theme in ['light', 'dark']:
            client.js(f"document.documentElement.dataset.theme='{theme}'")
            client.call('Emulation.setEmulatedMedia', {'media': 'print'})
            check(f'{theme}: impresión clara', client.js("getComputedStyle(document.body).backgroundColor==='rgb(255, 255, 255)' && getComputedStyle(document.querySelector('#actuar')).backgroundColor==='rgb(255, 255, 255)' && getComputedStyle(document.querySelector('#recursos .panel')).backgroundColor==='rgb(255, 255, 255)' && getComputedStyle(document.querySelector('#recursos .panel p')).color==='rgb(83, 102, 95)' && getComputedStyle(document.querySelector('#theme-toggle')).colorScheme==='light'"))
            client.call('Emulation.setEmulatedMedia', {'media': ''})
            check(f'{theme}: retorno de impresión conserva tema', client.js(f"document.documentElement.dataset.theme==='{theme}' && getComputedStyle(document.documentElement).colorScheme==='{theme}'"))
        client.call('Emulation.setEmulatedMedia', {'features': [{'name': 'prefers-reduced-motion', 'value': 'reduce'}]})
        client.js("document.documentElement.style.removeProperty('scroll-behavior')")
        check('Oscuro respeta movimiento reducido', client.js("getComputedStyle(document.documentElement).scrollBehavior==='auto' && getComputedStyle(document.querySelector('.hero-copy')).animationName==='none'"))
        load()
        check('Recarga restaura claro sin datos persistentes', client.js("!document.documentElement.hasAttribute('data-theme') && document.querySelector('#theme-toggle').getAttribute('aria-pressed')==='false' && !document.cookie && localStorage.length===0 && sessionStorage.length===0"))
        load(False)
        check('Sin JavaScript: claro, lectura y selector oculto', client.js("getComputedStyle(document.documentElement).colorScheme==='light' && document.querySelector('#theme-toggle').hidden && document.querySelector('#actuar').textContent.includes('Guarda evidencias') && document.querySelector('noscript').textContent.includes('Activa JavaScript')"))
        errors = [e for e in client.events if e.get('method') == 'Runtime.exceptionThrown' or (e.get('method') == 'Log.entryAdded' and e.get('params', {}).get('entry', {}).get('level') == 'error')]
        external = [e['params']['request']['url'] for e in client.events if e.get('method') == 'Network.requestWillBeSent' and e['params']['request']['url'].startswith(('http:', 'https:'))]
        check('Sin errores JavaScript/consola', not errors, errors)
        check('Sin peticiones HTTP/HTTPS del sitio', not external, external)
    finally:
        report['resumen'] = {'total': len(report['casos']), 'aprobadas': sum(row['correcto'] for row in report['casos']), 'fallidas': sum(not row['correcto'] for row in report['casos'])}
        (ROOT / 'verificacion' / 'temas-resultados.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps(report['resumen'], ensure_ascii=False))
        if client:
            try:
                client.call('Browser.close')
            except (OSError, RuntimeError):
                pass
            client.socket.close()
        if process:
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.terminate()
                process.wait(timeout=10)
        profile.cleanup()


if __name__ == '__main__':
    main()
