import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  g=b.new_context(viewport={'width':1280,'height':800}).new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e))); g.add_init_script("window.DG_SOUND_LOG=[]"); g.goto('http://localhost:8123/'); g.wait_for_selector('#st-panel'); time.sleep(1.2)
  up=lambda:g.locator('dg-clip').get_by_role('group').count(); st=lambda:g.locator('main [role=status]').all_inner_texts(); log=lambda:g.evaluate('DG_SOUND_LOG.slice(-1)')
  for name in ('it works','team gets out','team is lost'):
    g.locator('#st-panel').get_by_role('button',name=name).click(); t=time.time(); sh=res=end=None; pic=0
    while time.time()-t<13 and not (res and end):
      n=round(time.time()-t,1); u=up(); s=[x for x in st() if 'Kidnap' in x]
      if u and not sh: sh=n
      if s and not res: res=n
      if sh and not u and not end: end=n
      if name=='team gets out' and sh and n-sh>3.0 and not pic: g.screenshot(path='/home/claude/art/f1.png'); pic=1
      time.sleep(.1)
    print(name,'clip',sh,'to',end,'result at',res,log(),g.evaluate("document.querySelector('dg-clip').shadowRoot.textContent.slice(-330)")); time.sleep(4)
  g.locator('#st-panel').get_by_role('button',name='team is lost').click(); time.sleep(3); g.keyboard.press('Escape'); time.sleep(1); print('skip',up(),[x for x in st() if x],log())
  time.sleep(4); g.evaluate("DGSound.set('fxOn',false)"); g.locator('#st-panel').get_by_role('button',name='team is lost').click(); t=time.time(); time.sleep(1)
  while up(): time.sleep(.1)
  print('no effects, clip ended',round(time.time()-t,1),[x for x in st() if x],log()); 
  # the real order on a second run
  g.evaluate("DGSound.set('fxOn',true)"); g.locator('#st-panel').get_by_role('button',name='Be an established').click(); time.sleep(2.5); g.locator('nav button, [role=tab]').filter(has_text='ntelligence').first.click(); time.sleep(.8)
  K=g.locator('main').get_by_role('button',name='idnap').first; K.click(); time.sleep(11); K.click(); time.sleep(2.5); print('real failed order, clip:',up()); time.sleep(8); print([x for x in st() if x],log(),errs)
finally: srv.terminate()
