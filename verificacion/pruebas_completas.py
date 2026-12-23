"""Pruebas completas de opciones y evidencia visual de la aplicacion local."""
import base64,json,pathlib,subprocess,tempfile,time,urllib.request,os
from verificar import CDP, ROOT, CHROME
OUT=ROOT/'documentacion'; SHOTS=OUT/'capturas'
OUT.mkdir(exist_ok=True);SHOTS.mkdir(exist_ok=True)
SUITE=r"""(()=>{
const q=s=>document.querySelector(s);const rows=[];const bank={};
function record(name,ok,detail=''){rows.push({prueba:name,correcto:!!ok,detalle:detail});}
const activities=[{id:'quiz',answers:[1,2,0,1,2,0,1,2,0,1],size:3},{id:'tf',answers:[1,0,1,0,1],size:2},{id:'risk',answers:[0,1,2,3,4],size:5}];
function next(p){q(`#${p}-next`).click();}
function reset(p){q(p==='quiz'?'#quiz-restart':`#${p}-next`).click();}
for(const a of activities){
 bank[a.id]=[];
 for(let target=0;target<a.answers.length;target++){
  for(let choice=0;choice<a.size;choice++){
   let valid=true;let detail='';
   for(let i=0;i<a.answers.length;i++){
    const buttons=[...q(`#${a.id}-options`).children];
    const question=q(`#${a.id}-question`).textContent;
    const chosen=i===target?choice:a.answers[i];const correct=chosen===a.answers[i];
    if(choice===0 && i===target)bank[a.id].push({numero:i+1,pregunta:question,opciones:buttons.map(b=>b.textContent),indice_correcto:a.answers[i]});
    const oldScore=q(a.id==='quiz'?'#quiz-score':`#${a.id}-count`).textContent;
    buttons[chosen].click();
    const feedback=q(`#${a.id}-feedback`);const panel=feedback.querySelector('.learning-tip');
    const scoreBeforeDuplicate=q(a.id==='quiz'?'#quiz-score':`#${a.id}-count`).textContent;
    buttons[chosen].click();
    const right=buttons[a.answers[i]];
    let thisValid=buttons.every(b=>b.disabled)&&right.classList.contains('correct')&&feedback.classList.contains(correct?'success':'error')&&!q(`#${a.id}-next`).hidden&&scoreBeforeDuplicate===q(a.id==='quiz'?'#quiz-score':`#${a.id}-count`).textContent;
    if(correct)thisValid=thisValid&&!panel;
    else thisValid=thisValid&&!!panel&&panel.textContent.includes('Equivocarte')&&!!q(panel.querySelector('a').getAttribute('href'))&&panel.textContent.includes('pista');
    if(i===target){detail=`Seleccion ${choice+1}; ${correct?'acierto':'error con pista'}; respuesta correcta ${a.answers[i]+1}`;if(choice===0){bank[a.id][target].explicacion=feedback.querySelector(':scope > p').textContent;}}
    valid=valid&&thisValid;
    next(a.id);
    if(i<a.answers.length-1)valid=valid&&!q(`#${a.id}-feedback`).textContent&&!q(`#${a.id}-feedback .learning-tip`);
   }
   const score=a.answers.length-(choice===a.answers[target]?0:1);
   valid=valid&&q(`#${a.id}-question`).textContent===`Resultado: ${score} de ${a.answers.length}`;
   record(`${a.id} pregunta ${target+1} opcion ${choice+1}`,valid,detail);
   reset(a.id);
   record(`${a.id} reinicio tras pregunta ${target+1} opcion ${choice+1}`,q(`#${a.id}-options`).children.length===a.size&&!q(`#${a.id}-feedback`).textContent);
  }
 }
 for(let score=0;score<=a.answers.length;score++){
  for(let i=0;i<a.answers.length;i++){const buttons=q(`#${a.id}-options`).children;buttons[i<score?a.answers[i]:(a.answers[i]+1)%a.size].click();next(a.id);}
  const feedback=q(`#${a.id}-feedback`).textContent;
  const ok=q(`#${a.id}-question`).textContent===`Resultado: ${score} de ${a.answers.length}` && (a.id!=='quiz'||feedback.includes(score>=8?'Excelente':score>=5?'Buen trabajo':'Revisa'));
  record(`${a.id} resultado ${score} de ${a.answers.length}`,ok,feedback);
  reset(a.id);
 }
}
record('No avanzar sin responder quiz',(()=>{const before=q('#quiz-count').textContent;next('quiz');return before===q('#quiz-count').textContent;})());
record('No avanzar sin responder verdadero falso',(()=>{const before=q('#tf-count').textContent;next('tf');return before===q('#tf-count').textContent;})());
record('No avanzar sin responder riesgos',(()=>{const before=q('#risk-count').textContent;next('risk');return before===q('#risk-count').textContent;})());
return {casos:rows,banco:bank};
})()"""
def main():
 profile=tempfile.mkdtemp(prefix='dolores-sucre-informe-')
 process=subprocess.Popen([str(CHROME),'--headless=new','--disable-gpu','--no-first-run','--no-default-browser-check','--remote-debugging-port=0',f'--user-data-dir={profile}','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW)
 client=None
 try:
  portfile=pathlib.Path(profile)/'DevToolsActivePort'
  for _ in range(100):
   if portfile.exists():break
   time.sleep(.1)
  port=int(portfile.read_text().splitlines()[0])
  with urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list') as r:tabs=json.load(r)
  tab=next(t for t in tabs if t['type']=='page');client=CDP(port,'/'+tab['webSocketDebuggerUrl'].split('/',3)[3])
  for m in ['Runtime.enable','Log.enable','Network.enable','Page.enable']:client.call(m)
  client.call('Network.emulateNetworkConditions',{'offline':True,'latency':0,'downloadThroughput':0,'uploadThroughput':0})
  client.call('Emulation.setDeviceMetricsOverride',{'width':1280,'height':1100,'deviceScaleFactor':1,'mobile':False})
  def load():
   client.call('Page.navigate',{'url':(ROOT/'index.html').as_uri()})
   for _ in range(100):
    if client.js("document.querySelectorAll('#quiz-options button').length===3"):break
    time.sleep(.05)
   client.js("document.documentElement.style.scrollBehavior='auto'")
  load()
  version=client.call('Browser.getVersion')
  result=client.js(SUITE)
  extra=[]
  def check(name,condition,detail=''):extra.append({'prueba':name,'correcto':bool(condition),'detalle':detail})
  def click(selector):
   client.js(f"document.querySelector({json.dumps(selector)}).scrollIntoView({{block:'center'}})")
   rect=client.js(f"(()=>{{const r=document.querySelector({json.dumps(selector)}).getBoundingClientRect();return {{x:r.x+r.width/2,y:r.y+r.height/2}}}})()")
   client.call('Input.dispatchMouseEvent',{'type':'mousePressed','button':'left','clickCount':1,**rect})
   client.call('Input.dispatchMouseEvent',{'type':'mouseReleased','button':'left','clickCount':1,**rect})
  def capture(name,selector=None,height=None):
   params={'format':'png','captureBeyondViewport':True}
   if selector:
    client.js(f"document.querySelector({json.dumps(selector)}).scrollIntoView({{block:'start'}})")
    time.sleep(.12)
    rect=client.js(f"(()=>{{const r=document.querySelector({json.dumps(selector)}).getBoundingClientRect();return {{x:r.x+scrollX,y:r.y+scrollY,width:r.width,height:r.height}}}})()")
    if height:rect['height']=min(rect['height'],height)
    params['clip']={**rect,'scale':1}
   shot=client.call('Page.captureScreenshot',params);(SHOTS/name).write_bytes(base64.b64decode(shot['data']))
  load();time.sleep(1);capture('anexo-01-inicio.png','#inicio')
  capture('anexo-02-ayuda.png','#actuar')
  click('#quiz-options button:nth-child(2)')
  check('Respuesta quiz mediante clic de raton',client.js("document.querySelector('#quiz-feedback').classList.contains('success')"))
  capture('anexo-03-quiz-acierto.png','#quiz')
  load();click('#quiz-options button:nth-child(1)')
  check('Error quiz mediante clic de raton muestra pista',client.js("!!document.querySelector('#quiz-feedback .learning-tip')"))
  capture('anexo-04-quiz-error.png','#quiz')
  check('Enlace de repaso no reinicia el quiz',client.js("(()=>{document.querySelector('#quiz-feedback .learning-tip a').click();return document.querySelector('#quiz-score').textContent==='0 aciertos'&&!document.querySelector('#quiz-next').hidden;})()"))
  load();client.js("[1,2,0,1,2,0,1,2,0,1].forEach(a=>{document.querySelectorAll('#quiz-options button')[(a+1)%3].click();document.querySelector('#quiz-next').click();})")
  capture('anexo-05-quiz-resultado.png','#quiz')
  load();click('#tf-options button:nth-child(1)');capture('anexo-06-verdadero-falso-error.png','#tf-feedback')
  # Capturar el panel completo para mostrar la pregunta, respuesta y pista juntas.
  capture('anexo-06-verdadero-falso-error.png','#tf-feedback',None)
  client.js("document.querySelector('#tf-feedback').closest('article').id='tf-capture'")
  capture('anexo-06-verdadero-falso-error.png','#tf-capture')
  click('#risk-options button:nth-child(2)');client.js("document.querySelector('#risk-feedback').closest('article').id='risk-capture'");capture('anexo-07-riesgo-error.png','#risk-capture')
  client.js("document.querySelectorAll('[data-checklist] input').forEach((b,i)=>{if(i%2===0)b.click()})");capture('anexo-08-recursos.png','#recursos')
  client.call('Emulation.setDeviceMetricsOverride',{'width':390,'height':1100,'deviceScaleFactor':1,'mobile':True})
  load();click('#quiz-options button:nth-child(1)');capture('anexo-09-movil-error.png','#quiz')
  check('Panel de ayuda legible sin scroll horizontal movil',client.js("document.documentElement.scrollWidth<=innerWidth && document.querySelector('.learning-tip').getBoundingClientRect().right<=innerWidth"))
  client.call('Emulation.setDeviceMetricsOverride',{'width':1280,'height':1100,'deviceScaleFactor':1,'mobile':False})
  load();client.js("document.querySelector('#delitos details').open=true");capture('anexo-10-amenazas.png','#delitos',1100)
  load();client.call('Input.dispatchKeyEvent',{'type':'keyDown','key':'Tab','code':'Tab','windowsVirtualKeyCode':9});client.call('Input.dispatchKeyEvent',{'type':'keyUp','key':'Tab','code':'Tab','windowsVirtualKeyCode':9})
  check('Tab muestra enlace para saltar al contenido',client.js("document.activeElement.classList.contains('skip-link')"))
  client.call('Input.dispatchKeyEvent',{'type':'keyDown','key':'Enter','code':'Enter','windowsVirtualKeyCode':13});client.call('Input.dispatchKeyEvent',{'type':'keyUp','key':'Enter','code':'Enter','windowsVirtualKeyCode':13})
  check('Saltar al contenido mediante teclado',client.js("document.activeElement.id==='contenido'"))
  check('Paneles de feedback anunciables',client.js("['quiz','tf','risk'].every(p=>document.querySelector(`#${p}-feedback`).getAttribute('role')==='status')"))
  client.js("window.scrollTo(0,1000)");time.sleep(.2);check('Volver arriba visible al desplazarse',client.js("!document.querySelector('#back-top').hidden"))
  client.js("document.querySelector('#back-top').click()");time.sleep(.2);check('Volver arriba lleva al inicio',client.js("location.hash==='#inicio'"))
  check('Sin almacenamiento de respuestas',client.js("!document.cookie && !document.querySelector('input:not([type=checkbox])')"))
  errors=[e for e in client.events if e.get('method')=='Runtime.exceptionThrown' or (e.get('method')=='Log.entryAdded' and e.get('params',{}).get('entry',{}).get('level')=='error')]
  external=[e['params']['request']['url'] for e in client.events if e.get('method')=='Network.requestWillBeSent' and e['params']['request']['url'].startswith(('http:','https:'))]
  check('Sin errores de consola durante pruebas completas',not errors,str(errors))
  check('Sin peticiones externas durante pruebas completas',not external,str(external))
  general=json.loads((ROOT/'verificacion/resultados.json').read_text(encoding='utf-8'))
  result.update({'generales':general,'adicionales':extra,'fecha':'30 de septiembre de 2026','navegador':version['product'],'errores_consola':errors,'peticiones_externas':external})
  cases=general+result['casos']+extra
  result['resumen']={'total':len(cases),'aprobadas':sum(c['correcto'] for c in cases),'fallidas':sum(not c['correcto'] for c in cases),'combinaciones_de_respuesta':65}
  (OUT/'pruebas-completas.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
  print(json.dumps(result['resumen'],ensure_ascii=False));print('Capturas:',len(list(SHOTS.glob('*.png'))))
  if result['resumen']['fallidas']:raise AssertionError([c for c in cases if not c['correcto']])
 finally:
  if client:
   try:client.call('Browser.close')
   except Exception:pass
   client.socket.close()
  try:process.wait(timeout=10)
  except subprocess.TimeoutExpired:process.terminate()
if __name__=='__main__':main()
