import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_context(viewport={'width':1280,'height':1100}).new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
  g.goto('http://localhost:8123/')
  G=lambda:g.locator('section[aria-labelledby=gs-h]')
  for d in range(1,6):
    g.wait_for_selector('#st-panel'); time.sleep(1.3); print('\n',G().inner_text())
    li=G().locator('ol > li'); 
    for i in range(li.count()): assert len(li.nth(i).locator('p').all_inner_texts())==1,(d,i)
    if d==2: G().screenshot(path='/home/claude/e2.png'); G().get_by_role('button',name='Skip this').click(); time.sleep(.4); print('--',G().locator('ol li').nth(1).inner_text()); G().get_by_role('button',name='already saved').click(); time.sleep(.4); print('--',G().locator('ol li').nth(2).inner_text())
    g.get_by_role('button',name='Skip ahead one day').click(); time.sleep(1.5)
  g.set_viewport_size({'width':380,'height':800}); print(g.evaluate('document.documentElement.scrollWidth'),errs)
finally: srv.terminate()
