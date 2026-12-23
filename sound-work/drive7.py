import subprocess,time,re
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=user-gesture-required'])
  c=b.new_context(viewport={'width':1280,'height':900}); c.add_init_script('window.DG_SOUND_LOG=[]')
  g=c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
  L=lambda:g.evaluate('window.DG_SOUND_LOG.splice(0)'); T=lambda n:g.get_by_role('button',name=n,exact=True)
  sec=lambda:g.locator('section[aria-labelledby=brief-h]').inner_text().replace('\n',' | ')
  def brief(tag):
    L(); T('Hear your briefing').click(); time.sleep(1.2); l=L(); f=g.evaluate('document.activeElement.textContent'); T('Stop').first.click(); time.sleep(.3); print('##',tag,'\n   ',sec(),'\n   ',l,f)
  def press(*n):
    for x in n: T(x).click(); time.sleep(1.7)
    time.sleep(5)
  g.goto('http://localhost:8123/'); g.wait_for_selector('#st-panel',timeout=30000); time.sleep(1)
  brief('fresh')
  press('Our attack won'); brief('won')
  press('We lost ground','They attacked and we held'); brief('lost+held')
  press('Region lost to the dead ground','Officer captured','We capture an enemy officer','Contamination heading for us','Direct message from a real player','Message from a real player','Taunt from Gen. Moreau'); brief('full')
  press('Officer captured','We capture an enemy officer','Direct message from a real player','Treasury runs dry','Halfway report'); brief('fuller')
  g.screenshot(path='/home/claude/b1.png')
  g.reload(); g.wait_for_selector('#st-panel'); time.sleep(1); g.keyboard.press('Tab'); brief('after reload, messages not new')
  # let it play right through once
  T('Hear your briefing').click(); time.sleep(45); print('ended',T('Hear your briefing').count())
  T('Quiet night, clears the news').click(); time.sleep(2); g.wait_for_selector('#st-panel'); time.sleep(1); g.keyboard.press('Tab'); brief('quiet')
  g.evaluate("""()=>{window.DG_FAKE=1}""")
  g.set_viewport_size({'width':380,'height':800}); time.sleep(.5); print('overflow',g.evaluate('document.documentElement.scrollWidth')); print('ERR',errs)
finally: srv.terminate()
