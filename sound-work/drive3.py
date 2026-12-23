import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=user-gesture-required'])
  c=b.new_context(viewport={'width':1280,'height':900}); c.add_init_script('window.DG_SOUND_LOG=[]')
  g=c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
  L=lambda:g.evaluate('window.DG_SOUND_LOG.splice(0)'); body=g.locator('#console-body')
  S=lambda:[x for x in body.locator('[role=status]').all_inner_texts() if x]
  tab=lambda n:(g.locator('#console-nav').get_by_text(n).click(),time.sleep(.4))
  g.goto('http://localhost:8123/'); g.wait_for_selector('#st-panel',timeout=30000); time.sleep(1); g.keyboard.press('Tab')
  tab('Intelligence')
  bt=lambda n:body.get_by_role('button',name=n,exact=False)
  print([x for x in body.locator('button').evaluate_all('a=>a.map(b=>b.getAttribute("aria-label")||b.textContent)')])
  def go(q,label):
    q.focus(); t=time.time(); g.keyboard.press('Enter'); time.sleep(.6); a=L(),S(); 
    while not S() and time.time()-t<12: time.sleep(.05)
    print(label,a,'| text after %.1fs:'%(time.time()-t),S()[:1]); time.sleep(5)
  go(bt('Insert spy').first,'spy')
  for lab in ['Sabotage','Disruption','Rescue','Kidnap officer']:
    for i in (1,2): go(bt('Task detachment, '+lab),lab+str(i))
  go(bt('Task detachment, Rescue'),'rescue none held') if bt('Task detachment, Rescue').count() else print('rescue gone')
  g.get_by_role('button',name='Officer captured',exact=True).click(); time.sleep(7); print(L()); go(bt('Task detachment, Rescue'),'Rescue3')
  g.get_by_role('button',name='Officer captured',exact=True).click(); time.sleep(7); L()
  go(bt('Pay $').first,'pay'); go(bt('Interrogate').first,'interrogate'); go(bt('Task detachment, Kidnap'),'kidnap3'); go(bt('Demand ransom').first,'ransom')
  # order elsewhere while a mission is being reported
  bt('Task detachment, Sabotage').click(); time.sleep(.7); tab('Procurement'); body.get_by_role('button',name='Order').first.click(); time.sleep(3); print('interrupted',L(),S()); tab('Intelligence'); print('intel text',S())
  tab('Situation'); g.get_by_role('button',name='Show sound settings').click(); time.sleep(.3); g.get_by_role('checkbox',name='Voices').uncheck(); tab('Intelligence'); go(bt('Task detachment, Sabotage'),'voices off')
  g.reload(); g.wait_for_selector('#st-panel'); time.sleep(1); tab('Intelligence'); print('persist',bt('Network active').count()); print('ERR',errs)
finally: srv.terminate()
