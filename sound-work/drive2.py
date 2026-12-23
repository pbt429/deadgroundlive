import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=user-gesture-required'])
  c=b.new_context(viewport={'width':1280,'height':900}); c.add_init_script('window.DG_SOUND_LOG=[]')
  g=c.new_page(); errs=[]
  g.on('pageerror',lambda e:errs.append(str(e))); g.on('console',lambda m:errs.append('C '+m.text[:200]) if m.type=='error' else None)
  L=lambda:g.evaluate('window.DG_SOUND_LOG.splice(0)')
  B=lambda n:g.get_by_role('button',name=n,exact=True); body=g.locator('#console-body')
  tab=lambda n:(g.locator('#console-nav').get_by_text(n).click(),time.sleep(.4))
  g.goto('http://localhost:8123/'); g.wait_for_selector('#st-panel',timeout=30000); time.sleep(1)
  print('tabs',g.locator('#console-nav').inner_text().split('\n'))
  for t in ['Procurement','Build','Forces','Installations']:
    if g.locator('#console-nav').get_by_text(t).count(): tab(t); print(t,body.get_by_role('button',name='Order').count(),body.get_by_role('button',name='Begin construction').count(),body.get_by_role('button',name='Requires PL7').count()); 
    else: continue
    for nm in ['Order','Begin construction']:
      q=body.locator('button').filter(has_text=nm)
      for i in range(q.count()):
        if q.nth(i).inner_text().strip().lower()!=nm.lower(): continue
        q.nth(i).focus(); g.keyboard.press('Enter'); time.sleep(.9); print('  ',nm,i,L(),'|',[x for x in body.locator('[role=status]').all_inner_texts() if x][:1])
    q=body.locator('button').filter(has_text='uel')
    for i in range(q.count()): print('fuelbtn',q.nth(i).inner_text()); q.nth(i).click(); time.sleep(.9); print(L())
  time.sleep(1.5)
  def attack(m):
    tab('Campaign planner'); g.locator('#console-body select:has(option[value="siege"])').select_option(m); time.sleep(.3)
    body.get_by_role('button',name='advis',exact=False).first.click(); time.sleep(.3)
    lb=body.locator('button').filter(has_text='Launch')
    if not lb.count(): lb=body.locator('button').filter(has_text='ommit')
    lb.last.focus(); g.keyboard.press('Enter'); time.sleep(1.2); print(m,L())
  B('Quiet night, clears the news').click(); g.wait_for_selector('#st-panel'); time.sleep(1); L()
  time.sleep(20); g.keyboard.press('Tab'); time.sleep(2); print('orders arrive',L())
  for m in ['assault','raid','airstrike','siege','helo','missile']:
    attack(m); time.sleep(27); print('   result',L())
  attack('assault'); time.sleep(27); print('   second assault result',L())
  B('Our attack won').click(); time.sleep(.2); B('Our attack failed').click(); time.sleep(12); print('both',L())
  B('We lost ground').click(); time.sleep(7); print('lost ground',L())
  # order during a news call-out
  B('Our attack won').click(); time.sleep(2); tab(T:='Build' if g.locator('#console-nav').get_by_text('Build').count() else 'Procurement'); body.locator('button').filter(has_text='Order').first.click(); time.sleep(9); print('order interrupts then resumes',L())
  tab('Situation'); B('Hear your officer').click(); time.sleep(.4); B('Our attack won').click(); time.sleep(14); print('news waits for officer',L())
  # offline: result before first key press
  B('Our attack failed').click(); g.reload(); g.wait_for_selector('#st-panel'); time.sleep(1.5); print('reload, no key',L()); g.keyboard.press('Tab'); time.sleep(3); print('after key',L())
  B('Show sound settings').click(); time.sleep(.3); g.get_by_role('checkbox',name='Voices').uncheck(); time.sleep(4); L(); B('Our attack won').click(); time.sleep(6); print('voices off',L()); attack('raid')
  tab('Situation'); g.get_by_role('checkbox',name='Voices').check(); g.get_by_role('checkbox',name='Effects').uncheck(); time.sleep(5); L(); attack('raid')
  print('ERR',errs[:8])
finally: srv.terminate()
