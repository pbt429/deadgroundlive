import subprocess,time,sys
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  c=b.new_context(viewport={'width':1280,'height':900},permissions=['clipboard-read','clipboard-write']); c.add_init_script('window.DG_SOUND_LOG=[]')
  g=c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
  G=lambda:g.locator('section[aria-labelledby=gs-h]'); T=lambda n:g.get_by_role('button',name=n,exact=True)
  L=lambda:g.evaluate('window.DG_SOUND_LOG.splice(0)'); F=lambda:g.evaluate('(document.activeElement.innerText||"").split("\\n")[0].slice(0,60)')
  ready=lambda:(g.wait_for_selector('#st-panel',timeout=30000),time.sleep(1.2))
  g.goto('http://localhost:8123/'); ready(); print('established player guide:',G().count(),T('Skip ahead one day').count())
  for start in sys.argv[1:]:
    T('Be a brand new player, %s start'%start).click(); time.sleep(1.5); ready()
    for day in range(1,7):
      print('\n==== %s day %d: %s'%(start,day,G().locator('h3').inner_text() if G().count() else 'NO GUIDE'))
      if not G().count(): print('show button',g.get_by_role('button',name='Show my day',exact=False).count()); break
      print(G().locator('p').first.inner_text())
      if day in(1,3): g.screenshot(path='/home/claude/d%d.png'%day)
      stuck=0
      for i in range(16):
        cur=G().locator('ol li',has=g.locator('p'))
        if not cur.count(): break
        txt=cur.first.inner_text().replace('\n\n',' / ').replace('\n',' / '); bt=cur.first.locator('button')
        print('  *',txt)
        if not bt.count(): time.sleep(21.5); stuck+=1; 
        else:
          l=bt.first.inner_text(); bt.first.focus(); g.keyboard.press('Enter'); time.sleep(1)
          if 'BRIEFING' in l.upper(): time.sleep(1); T('Stop').first.wait_for(state='detached',timeout=60000); time.sleep(.6)
          elif 'PACT' in l or 'SPY' in l: time.sleep(4)
          st=G().locator('[role=status]').inner_text() if G().count() else ''
          print('     pressed',l,'| status:',st,'| sound',L()[-1:],'| focus:',F())
        if stuck>4: print('STUCK'); break
      print('  END:',G().locator('p').first.inner_text())
      time.sleep(21); T('Skip ahead one day').click(); time.sleep(1.5); ready(); L()
  T('Be a brand new player, easy start').click(); time.sleep(1.5); ready(); T('Skip ahead one day').click(); time.sleep(1.5); ready()
  G().get_by_role('button',name='Hide these instructions').click(); time.sleep(.4); print('hidden',G().count(),g.get_by_role('button',name='Show my day',exact=False).all_inner_texts()); T('Skip ahead one day').click(); time.sleep(1.5); ready(); print('next day back:',G().count())
  g.locator('#console-nav').get_by_text('Season rules').click(); time.sleep(.5); R=g.locator('section[aria-labelledby=gs5-h]'); print(R.inner_text())
  for i in range(5): R.locator('button').nth(i).click(); time.sleep(.2); print(R.locator('button').nth(i).get_attribute('aria-expanded'),R.locator('ol li').count(),F())
  g.set_viewport_size({'width':380,'height':800}); time.sleep(.4); print('overflow',g.evaluate('document.documentElement.scrollWidth')); print('ERR',errs)
finally: srv.terminate()
