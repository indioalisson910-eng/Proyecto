"""Verificacion opcional con Python estandar y Chrome. No es parte del sitio."""
import base64, json, os, pathlib, socket, struct, subprocess, tempfile, time, urllib.request
ROOT = pathlib.Path(__file__).resolve().parents[1]
CHROME = pathlib.Path(os.environ.get('PROGRAMFILES', 'C:/Program Files')) / 'Google/Chrome/Application/chrome.exe'
class CDP:
    def __init__(self, port, path):
        self.socket = socket.create_connection(('127.0.0.1', port), timeout=20)
        key = base64.b64encode(os.urandom(16)).decode()
        self.socket.sendall(f'GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\nSec-WebSocket-Key: {key}\r\nSec-WebSocket-Version: 13\r\n\r\n'.encode())
        header = b''
        while not header.endswith(b'\r\n\r\n'): header += self.socket.recv(1)
        assert b'101' in header, header
        self.counter = 0
        self.events = []
    def read(self, n):
        result = b''
        while len(result) < n:
            part = self.socket.recv(n-len(result))
            if not part: raise ConnectionError('Chrome cerro la conexion')
            result += part
        return result
    def send(self, data):
        payload = json.dumps(data).encode()
        mask = os.urandom(4)
        n = len(payload)
        header = bytes([129, 128 | n]) if n < 126 else bytes([129, 254]) + struct.pack('!H', n) if n < 65536 else bytes([129,255]) + struct.pack('!Q', n)
        self.socket.sendall(header + mask + bytes(v ^ mask[i % 4] for i, v in enumerate(payload)))
    def receive(self):
        data = b''
        while True:
            first, second = self.read(2)
            size = second & 127
            if size == 126: size = struct.unpack('!H', self.read(2))[0]
            if size == 127: size = struct.unpack('!Q', self.read(8))[0]
            mask = self.read(4) if second & 128 else None
            chunk = self.read(size)
            if mask: chunk = bytes(v ^ mask[i % 4] for i,v in enumerate(chunk))
            if first & 15 == 8: raise ConnectionError('WebSocket cerrado')
            data += chunk
            if first & 128: return json.loads(data)
    def call(self, method, params=None):
        self.counter += 1
        self.send({'id':self.counter,'method':method,'params':params or {}})
        while True:
            response = self.receive()
            if response.get('id') == self.counter:
                if 'error' in response: raise RuntimeError(response['error'])
                return response.get('result', {})
            self.events.append(response)
    def js(self, expression):
        result = self.call('Runtime.evaluate', {'expression':expression,'returnByValue':True,'awaitPromise':True})
        if 'exceptionDetails' in result: raise RuntimeError(result['exceptionDetails'])
        return result.get('result',{}).get('value')

def main():
    profile = tempfile.mkdtemp(prefix='dolores-sucre-qa-')
    process = subprocess.Popen([str(CHROME),'--headless=new','--disable-gpu','--no-first-run','--no-default-browser-check','--remote-debugging-port=0',f'--user-data-dir={profile}','about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=subprocess.CREATE_NO_WINDOW)
    client = None
    report = []
    def check(name, condition):
        report.append({'prueba':name,'correcto':bool(condition)})
        if not condition: raise AssertionError(name)
    try:
        port_file = pathlib.Path(profile) / 'DevToolsActivePort'
        for _ in range(100):
            if port_file.exists(): break
            time.sleep(.1)
        port = int(port_file.read_text().splitlines()[0])
        with urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list') as response: tabs = json.load(response)
        tab = next(t for t in tabs if t['type']=='page')
        path = '/' + tab['webSocketDebuggerUrl'].split('/',3)[3]
        client = CDP(port,path)
        client.call('Runtime.enable'); client.call('Log.enable'); client.call('Network.enable'); client.call('Page.enable')
        client.call('Network.emulateNetworkConditions',{'offline':True,'latency':0,'downloadThroughput':0,'uploadThroughput':0})
        client.call('Emulation.setDeviceMetricsOverride',{'width':1440,'height':1000,'deviceScaleFactor':1,'mobile':False})
        client.call('Page.navigate',{'url':(ROOT/'index.html').as_uri()})
        for _ in range(100):
            if client.js("document.querySelectorAll('#quiz-options button').length === 3"): break
            time.sleep(.1)
        check('Carga por file:// con red desactivada',client.js("location.protocol === 'file:' && document.querySelectorAll('#quiz-options button').length===3"))
        check('Todos los enlaces internos tienen destino',client.js("[...document.querySelectorAll('a[href^=\"#\"]')].every(a=>document.getElementById(a.hash.slice(1)))"))
        check('Imagen local cargada',client.js("[...document.images].every(i=>i.complete && i.naturalWidth>0)"))
        check('Sin IDs duplicados',client.js("(()=>{const a=[...document.querySelectorAll('[id]')].map(x=>x.id);return a.length===new Set(a).size})()"))
        check('Sin estilos ni eventos inline',client.js("!document.querySelector('[style],[onclick],[onload]')"))
        test_quiz = """(()=>{
          const answers=[1,2,0,1,2,0,1,2,0,1]; const outcomes=[];
          for(const score of [10,8,7,5,4,0]) {
            if(!document.querySelector('#quiz-restart').hidden) document.querySelector('#quiz-restart').click();
            answers.forEach((answer,i)=>{
              const options=[...document.querySelectorAll('#quiz-options button')];
              const choice=i<score?answer:(answer+1)%3;
              options[choice].click();
              if(!options.every(b=>b.disabled)) throw Error('Respuesta doble permitida');
              if(!document.querySelector('#quiz-feedback').textContent.includes('respuesta correcta')) throw Error('Falta explicacion');
              document.querySelector('#quiz-next').click();
            });
            const title=document.querySelector('#quiz-question').textContent;
            const feedback=document.querySelector('#quiz-feedback').textContent;
            outcomes.push(title===`Resultado: ${score} de 10` && document.querySelector('#quiz-progress').value===10 && feedback.includes(score>=8?'Excelente':score>=5?'Buen trabajo':'Revisa'));
          }
          document.querySelector('#quiz-restart').click();
          return outcomes.every(Boolean) && document.querySelector('#quiz-progress').value===0 && document.querySelector('#quiz-score').textContent==='0 aciertos';
        })()"""
        check('Quiz: 10, 8, 7, 5, 4 y 0 puntos, bloqueo y reinicio',client.js(test_quiz))
        for prefix, answers in [('tf',[1,0,1,0,1]),('risk',[0,1,2,3,4])]:
            test = """(()=>{const p=PREFIX;const answers=ANSWERS;for(let round=0;round<2;round++){answers.forEach((a)=>{const buttons=[...document.querySelectorAll(`#${p}-options button`)];buttons[round===0?a:(a+1)%buttons.length].click();if(!buttons.every(b=>b.disabled))throw Error('Sin bloqueo');document.querySelector(`#${p}-next`).click();});if(document.querySelector(`#${p}-question`).textContent!==`Resultado: ${round===0?5:0} de 5`)return false;document.querySelector(`#${p}-next`).click();}return document.querySelector(`#${p}-count`).textContent.startsWith('1 de 5');})()""".replace('PREFIX',json.dumps(prefix)).replace('ANSWERS',json.dumps(answers))
            check(prefix+': aciertos, errores, resultado y reinicio',client.js(test))
        check('Checklists: contar y reiniciar ambas listas',client.js("""(()=>{return [...document.querySelectorAll('[data-checklist]')].every(list=>{const boxes=[...list.querySelectorAll('input')];boxes.forEach(b=>b.click());const ok=list.querySelector('.checklist-status').textContent.startsWith(`${boxes.length} de ${boxes.length}`);list.querySelector('button').click();return ok && boxes.every(b=>!b.checked) && list.querySelector('.checklist-status').textContent.startsWith('0 de');});})()"""))
        check('Tarjetas desplegables abren y cierran',client.js("[...document.querySelectorAll('details')].every(d=>{d.querySelector('summary').click();const opened=d.open;d.querySelector('summary').click();return opened&&!d.open;})"))
        for width in [1440,1024,768,390,320]:
            client.call('Emulation.setDeviceMetricsOverride',{'width':width,'height':1000,'deviceScaleFactor':1,'mobile':False})
            time.sleep(.1)
            check(f'Sin desbordamiento horizontal a {width}px',client.js('document.documentElement.scrollWidth <= innerWidth'))
            if width == 390:
                check('Menu movil: abrir, navegar y cerrar',client.js("(()=>{const t=document.querySelector('.menu-toggle');t.click();const opened=t.getAttribute('aria-expanded')==='true';document.querySelector('#menu a[href=\"#actuar\"]').click();return opened && t.getAttribute('aria-expanded')==='false' && document.activeElement.id==='actuar';})()"))
                check('Menu movil: cierre con Escape',client.js("(()=>{const t=document.querySelector('.menu-toggle');t.click();document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape'}));return t.getAttribute('aria-expanded')==='false' && document.activeElement===t;})()"))
            client.js("document.documentElement.style.scrollBehavior='auto';window.scrollTo(0,0)")
            time.sleep(1)
            if width in [1440,390]:
                shot = client.call('Page.captureScreenshot',{'format':'png','captureBeyondViewport':False})
                (ROOT/'verificacion'/f'vista-{width}.png').write_bytes(base64.b64decode(shot['data']))
        client.call('Emulation.setDeviceMetricsOverride',{'width':1440,'height':1000,'deviceScaleFactor':1,'mobile':False})
        for section in ['actuar','actividades']:
            client.js(f"document.querySelector('#{section}').scrollIntoView()")
            time.sleep(1)
            shot=client.call('Page.captureScreenshot',{'format':'png','captureBeyondViewport':False})
            (ROOT/'verificacion'/f'{section}.png').write_bytes(base64.b64decode(shot['data']))
        client.call('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-reduced-motion','value':'reduce'}]})
        client.js("document.documentElement.style.removeProperty('scroll-behavior')")
        check('Respeta movimiento reducido',client.js("getComputedStyle(document.documentElement).scrollBehavior==='auto'"))
        client.call('Emulation.setEmulatedMedia',{'media':'print'})
        check('Impresion enfocada en ayuda y recursos',client.js("getComputedStyle(document.querySelector('#actividades')).display==='none' && getComputedStyle(document.querySelector('#actuar')).display!=='none'"))
        client.js("window.dispatchEvent(new Event('beforeprint'))")
        check('Evidencias visibles para impresion',client.js("document.querySelector('#actuar details').open"))
        client.js("window.dispatchEvent(new Event('afterprint'))")
        check('Estado restaurado tras impresion',client.js("!document.querySelector('#actuar details').open"))
        client.call('Emulation.setEmulatedMedia',{'media':''})
        errors=[e for e in client.events if e.get('method')=='Runtime.exceptionThrown' or (e.get('method')=='Log.entryAdded' and e.get('params',{}).get('entry',{}).get('level')=='error')]
        external=[e['params']['request']['url'] for e in client.events if e.get('method')=='Network.requestWillBeSent' and e['params']['request']['url'].startswith(('http:','https:'))]
        check('Sin errores JavaScript ni consola',not errors)
        check('Sin solicitudes HTTP/HTTPS del sitio',not external)
        print(json.dumps({'pruebas':len(report),'correctas':sum(r['correcto'] for r in report),'errores':errors,'solicitudes_externas':external},ensure_ascii=False))
    finally:
        (ROOT/'verificacion'/'resultados.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
        if client:
            try: client.call('Browser.close')
            except Exception: pass
            client.socket.close()
        try: process.wait(timeout=10)
        except subprocess.TimeoutExpired: process.terminate()
if __name__=='__main__': main()
