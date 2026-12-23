import sys,base64,pathlib,subprocess,tempfile,time,json,urllib.request
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'verificacion'))
from verificar import CDP,ROOT,CHROME
profile=tempfile.mkdtemp(prefix='dolores-capturas-finales-')
process=subprocess.Popen([str(CHROME),'--headless=new','--disable-gpu','--no-first-run','--no-default-browser-check','--remote-debugging-port=0',f'--user-data-dir={profile}','about:blank'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,creationflags=subprocess.CREATE_NO_WINDOW)
client=None
try:
 portfile=pathlib.Path(profile)/'DevToolsActivePort'
 for _ in range(100):
  if portfile.exists():break
  time.sleep(.1)
 port=int(portfile.read_text().splitlines()[0])
 with urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list') as response:tabs=json.load(response)
 tab=next(t for t in tabs if t['type']=='page');client=CDP(port,'/'+tab['webSocketDebuggerUrl'].split('/',3)[3])
 client.call('Page.enable');client.call('Runtime.enable');client.call('Network.enable')
 client.call('Network.emulateNetworkConditions',{'offline':True,'latency':0,'downloadThroughput':0,'uploadThroughput':0})
 client.call('Emulation.setDeviceMetricsOverride',{'width':1440,'height':1200,'deviceScaleFactor':1,'mobile':False})
 client.call('Emulation.setEmulatedMedia',{'features':[{'name':'prefers-reduced-motion','value':'reduce'}]})
 client.call('Page.navigate',{'url':(ROOT/'index.html').as_uri()})
 for _ in range(100):
  if client.js("document.querySelectorAll('#quiz-options button').length===3"):break
  time.sleep(.1)
 def capture(selector,name):
  client.js(f"document.querySelector({json.dumps(selector)}).scrollIntoView({{block:'start'}})")
  rect=client.js(f"(()=>{{const r=document.querySelector({json.dumps(selector)}).getBoundingClientRect();return {{x:r.x+scrollX,y:r.y+scrollY,width:r.width,height:r.height,scale:1}}}})()")
  shot=client.call('Page.captureScreenshot',{'format':'png','clip':rect,'captureBeyondViewport':True})
  (ROOT/'documentacion/capturas'/name).write_bytes(base64.b64decode(shot['data']))
 capture('#inicio','anexo-01-inicio.png')
 client.js("document.querySelectorAll('[data-checklist] input').forEach((b,i)=>{if(i%2===0)b.click()})")
 capture('#recursos','anexo-08-recursos.png')
 client.js("document.querySelector('#delitos details').open=true")
 capture('#delitos .threat','anexo-10-amenazas.png')
 print('Tres capturas revisadas y actualizadas.')
finally:
 if client:
  try:client.call('Browser.close')
  except Exception:pass
  client.socket.close()
 try:process.wait(timeout=10)
 except subprocess.TimeoutExpired:process.terminate()
