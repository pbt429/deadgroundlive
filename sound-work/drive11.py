import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_context().new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
  # a browser that already holds the old practice world, like Paul's
  g.goto('http://localhost:8123/manifest.webmanifest'); g.evaluate("()=>{localStorage['deadground.soundtest3']='{\"regions\":[],\"taken\":[]}';localStorage['deadground.start.me']='{\"start\":-99999,\"hidden\":1}';localStorage['deadground.seen.me']='500'}")
  R=lambda:(g.wait_for_selector('#st-panel',timeout=30000),time.sleep(1.3)); H=lambda:g.locator('#console-body h2, #console-body h3').all_inner_texts()[:4]
  g.goto('http://localhost:8123/'); R(); print('open:',H())
  T=lambda n:(g.get_by_role('button',name=n,exact=True).click(),time.sleep(1.5),R())
  T('Skip ahead one day'); print('day2:',H()); T('Be an established general with a busy day'); print('established:',H()); g.reload(); R(); print('reload:',H()); T('Start the practice world over'); print('over:',H()); T('Be a brand new player, hard start'); print('hard:',H()); print(errs)
finally: srv.terminate()
