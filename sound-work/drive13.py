import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
O='/home/claude/art/'
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=user-gesture-required'])
  def page(**k):
    c=b.new_context(**k); g=c.new_page(); g.errs=[]; g.on('pageerror',lambda e:g.errs.append(str(e))); g.add_init_script("window.DG_SOUND_LOG=[]"); g.goto('http://localhost:8123/'); g.wait_for_selector('#st-panel'); time.sleep(1.2); return g
  vid="document.querySelector('dg-title').shadowRoot.querySelector('video')"
  g=page(viewport={'width':1280,'height':800})
  g.get_by_role('button',name='See the title screen').click(); g.wait_for_selector('dg-title',state='attached'); time.sleep(3)
  print('title playing', g.evaluate(vid+".currentTime"), g.evaluate(vid+".currentSrc")); g.screenshot(path=O+'t1.png')
  print([h.inner_text() for h in g.get_by_role('heading').all()][:4]); 
  g.get_by_role('button',name='Stop the movement').click(); print('stopped', g.evaluate(vid)); print(g.get_by_role('img').first.get_attribute('alt')[:60]); g.get_by_role('button',name='Play the movement').click(); time.sleep(.5)
  g.get_by_label('Your general').fill('Tester'); g.get_by_label('I have read').check(); g.get_by_role('button',name='Take command').click() if g.get_by_role('button',name='Take command').count() else g.locator('form button[type=submit]').click(); time.sleep(1); print([h.inner_text() for h in g.get_by_role('heading').all()][:3])
  print(g.errs)
  g=page(viewport={'width':1280,'height':800})
  log=lambda:g.evaluate('DG_SOUND_LOG')
  sts=lambda:[x for x in g.locator('main [role=status]').all_inner_texts() if x.strip()]
  g.get_by_role('button',name='Be an established').click(); time.sleep(2.5)
  g.locator('nav button, [role=tab]').filter(has_text='ntelligence').first.click(); time.sleep(.8)
  btns=[x.get_attribute('aria-label') or x.inner_text() for x in g.get_by_role('button').all()]; print([x for x in btns if 'idnap' in x])
  K=lambda:g.locator('main').get_by_role('button',name='idnap').first
  K().scroll_into_view_if_needed(); K().click(); t0=time.time(); shots=0
  while time.time()-t0<11:
    s=g.locator('dg-clip').get_by_role('group').count(); st=sts(); print(round(time.time()-t0,1),'clip',s,st,log()[-1:]) 
    if shots==0 and time.time()-t0>3: g.screenshot(path=O+'c1.png'); shots=1
    if st and not s: break
    time.sleep(.7)
  g.screenshot(path=O+'c2.png'); print(g.locator('dg-clip').inner_text() , g.evaluate("document.activeElement.innerText||document.activeElement.getAttribute('aria-label')"))
  # second goes wrong: no clip
  K().click(); time.sleep(1.5); print('lost run, clip:',g.locator('dg-clip').get_by_role('group').count()); time.sleep(5); print(sts(),log()[-2:])
  # third: skip with the button
  K().click(); time.sleep(2); g.get_by_role('button',name='Skip the clip').click(); time.sleep(.8); print('skip',g.locator('dg-clip').get_by_role('group').count(),sts(),log()[-2:]); print('focus',g.evaluate("document.activeElement.tagName+':'+(document.activeElement.shadowRoot?document.activeElement.shadowRoot.activeElement.textContent:'')"))
  g.get_by_role('button',name='Watch the clip again').click(); time.sleep(1); g.keyboard.press('Escape'); time.sleep(.3); print('esc',g.locator('dg-clip').get_by_role('group').count())
  time.sleep(3); g.evaluate("DGSound.set('voiceOn',false)"); K().click(); time.sleep(4); K().click(force=True) if False else None
  time.sleep(4); 
  g.evaluate("DGSound.set('fxOn',false)"); 
  K().click(); t=time.time(); time.sleep(2); print('silent clip',g.locator('dg-clip').get_by_role('group').count(),sts()); time.sleep(6.5); print(g.locator('dg-clip').get_by_role('group').count(),sts())
  g.locator('nav button, [role=tab]').filter(has_text='ituation').first.click(); time.sleep(.6); m=g.get_by_label('Moving pictures'); print('switch',m.is_checked()); m.uncheck(); m.scroll_into_view_if_needed(); g.screenshot(path=O+'s1.png'); print(g.evaluate('DGArt.motion()'))
  g.locator('#st-panel').get_by_role('button',name='kidnapping').click(); time.sleep(2); print('still',g.evaluate("[!!document.querySelector('dg-clip').shadowRoot.querySelector('video'),!!document.querySelector('dg-clip').shadowRoot.querySelector('img')]")); print(g.errs)
  g=page(viewport={'width':380,'height':760},device_scale_factor=2,has_touch=True); g.locator('#st-panel').get_by_role('button',name='kidnapping').click(); time.sleep(3.2); g.screenshot(path=O+'p2.png'); time.sleep(7); g.get_by_role('button',name='See the title screen').click(); g.wait_for_selector('dg-title',state='attached'); time.sleep(2.5); g.screenshot(path=O+'p1.png'); print('phone',g.evaluate('document.documentElement.scrollWidth'),g.evaluate(vid+'.currentSrc'),g.errs)
  g=page(viewport={'width':900,'height':760},reduced_motion='reduce'); print('reduced',g.evaluate('DGArt.motion()'))
finally: srv.terminate()
