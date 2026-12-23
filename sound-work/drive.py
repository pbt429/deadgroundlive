import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=user-gesture-required'])
  c=b.new_context(viewport={'width':1280,'height':900}); c.add_init_script('window.DG_SOUND_LOG=[]')
  g=c.new_page(); errs=[]; reqs=[]
  g.on('pageerror',lambda e:errs.append(str(e))); g.on('request',lambda r:reqs.append(r.url) if 'localhost' not in r.url and not r.url.startswith(('blob','data')) else None)
  g.on('console',lambda m:errs.append('C '+m.text[:200]) if m.type=='error' else None)
  L=lambda:g.evaluate('window.DG_SOUND_LOG.splice(0)')
  def b_(n,exact=True): return g.get_by_role('button',name=n,exact=exact)
  g.goto('http://localhost:8123/'); g.wait_for_selector('#st-panel',timeout=30000); time.sleep(1); print('load',L())
  for lab in ['We lost ground','They attacked and we held','Our attack won','Our attack failed','Air campaign results','New troops ready','Expedition comes back','Treasury runs dry','Contamination heading for us','Region lost to the dead ground','Officer captured','Halfway report','A lot at once','Taunt from Gen. Moreau','Taunt from Gen. Okafor','Message from a real player']:
    b_(lab).click(); time.sleep(2.6); print(lab,L())
  b_('Hear your officer').click(); time.sleep(1); print('officer',L(),g.evaluate("document.activeElement.textContent"),b_('Stop').count()); 
  b_('Stop').first.click(); time.sleep(.4); print('stopped, label back',b_('Hear your officer').count())
  pl=g.get_by_role('button',name='Play Gen.',exact=False); print('play buttons',pl.count()); 
  names=[pl.nth(i).get_attribute('aria-label') for i in range(pl.count())]; print(sorted(set(names)))
  pl.first.click(); time.sleep(.8); print('radio',L(),'focus',g.evaluate("document.activeElement.getAttribute('aria-label')"))
  time.sleep(6); print('label after end',g.evaluate("document.activeElement.getAttribute('aria-label')"))
  b_('Quiet night, clears the news').click(); g.wait_for_selector('#st-panel'); time.sleep(1); b_('Hear your officer').click(); time.sleep(.8); print('quiet',L())
  b_('Come back tomorrow: reload with fresh news').click(); time.sleep(1.5); g.wait_for_selector('#st-panel'); time.sleep(1); print('after reload before key',L()); g.keyboard.press('Tab'); time.sleep(1); print('after first key',L())
  b_('Hear your officer').click(); time.sleep(1); print('officer lots',L(), g.locator('p',has_text='A lot happened').first.inner_text())
  b_('Stop').first.click()
  b_('Show sound settings').click(); time.sleep(.5); g.get_by_label('Effects volume').select_option('4'); time.sleep(.6); print('fxvol',L())
  g.get_by_role('checkbox',name='Background').check(); time.sleep(1.2); print('bg',L(),g.evaluate('localStorage["deadground.sound"]')); g.get_by_role('checkbox',name='Background').uncheck()
  g.get_by_role('checkbox',name='Effects').uncheck(); L(); b_('We lost ground').click(); time.sleep(2.5); print('fx off',L()); g.get_by_role('checkbox',name='Effects').check(); time.sleep(.5); L()
  g.screenshot(path='/home/claude/s1.png')
  for m in ['assault','raid','airstrike','siege','helo','missile']:
    g.locator('#console-nav').get_by_text('Campaign planner').click(); time.sleep(.4)
    sels=g.locator('#console-body select'); 
    if m=='assault': print('selects',sels.count(),[x for x in g.locator('#console-body button').all_inner_texts()][:14])
    s=g.locator('#console-body select:has(option[value="siege"])'); s.select_option(m); time.sleep(.3)
    g.locator('#console-body').get_by_role('button',name='advis',exact=False).first.click(); time.sleep(.4)
    lb=g.locator('#console-body button').filter(has_text='Launch'); 
    if not lb.count(): lb=g.locator('#console-body button').filter(has_text='ommit'); 
    lb.last.click(); time.sleep(1); print(m,L(),g.locator('#console-body [role=status]').first.inner_text()[:90])
  g.locator('#console-nav').get_by_text('Dead ground').click(); time.sleep(.5)
  gb=g.get_by_role('button',name='Geiger reading',exact=False)
  for i in range(gb.count()): gb.nth(i).click(); time.sleep(.7); print(gb.nth(i).get_attribute('aria-label'),L())
  g.get_by_role('button',name='Send expedition',exact=False).first.click(); time.sleep(.8); print('exp',L())
  time.sleep(19); print('results',L())
  g.locator('#console-nav').get_by_text('Messages').click(); time.sleep(.5); q=g.locator('#console-body').get_by_role('button',name='Play Gen.',exact=False); print('msg plays',q.count()); q.first.click(); time.sleep(.6); print(L())
  print('ERR',errs[:8]); print('EXT',sorted(set(reqs))[:12])
  g.set_viewport_size({'width':390,'height':800}); g.locator('#console-nav').get_by_text('Situation').click(); time.sleep(.5); print('overflow',g.evaluate('document.documentElement.scrollWidth')); g.screenshot(path='/home/claude/s2.png')
finally: srv.terminate()
