import subprocess,time
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8123','-d','/home/claude/deadgroundlive'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);time.sleep(1)
try:
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
  c=b.new_context(viewport={'width':1280,'height':900},permissions=['clipboard-read','clipboard-write']); c.add_init_script('window.DG_SOUND_LOG=[]')
  g=c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)))
  sec=lambda:g.locator('section[aria-labelledby=gs-h]').inner_text() if g.locator('section[aria-labelledby=gs-h]').count() else '(no guide)'
  G=lambda:g.locator('section[aria-labelledby=gs-h]')
  L=lambda:g.evaluate('window.DG_SOUND_LOG.splice(0)')
  F=lambda:g.evaluate('(document.activeElement.innerText||"").slice(0,70)')
  g.goto('http://localhost:8123/'); g.wait_for_selector('#st-panel',timeout=30000); time.sleep(1); print('established player:',sec())
  def new(home): g.evaluate('h=>DG_NEWCOMER(h)',home); g.reload(); g.wait_for_selector('#st-panel'); time.sleep(1)
  for h in ['ashlands','iron_marches','maghreb_line','equatorial_green','siberian_waste','monsoon_arch','andine_shelf','southern_cone']:
    new(h); print('\n##',h,'|',G().locator('li p').first.inner_text(),'|',G().locator('li button').all_inner_texts())
  def step(name): 
    q=G().get_by_role('button',name=name,exact=False).first; q.focus(); g.keyboard.press('Enter'); time.sleep(1.2); print('\n>>',name,'| focus:',F(),'| sound',L(),'\n',sec())
  for home in ['siberian_waste']:
    new(home); print('\n\n========',home,'\n',sec()); g.screenshot(path='/home/claude/g_%s.png'%home)
    for i in range(14):
      if not G().get_by_role('listitem').count(): break
      bt=G().locator('ol button'); 
      if not bt.count(): time.sleep(22); L(); print('   ...waited |',G().locator('ol li h4',has_text='do this now').all_inner_texts(), G().locator('ol p').all_inner_texts()); 
      else:
        step(bt.first.inner_text())
    print('END',sec())
  G().get_by_role('button',name='Close this guide').click(); time.sleep(.5); print('closed:',sec(), '| focus',F()); g.reload(); g.wait_for_selector('#st-panel'); time.sleep(1); print('after reload:',sec())
  g.locator('#console-nav').get_by_text('Season rules').click(); time.sleep(.4); g.get_by_role('button',name='Open the get started guide').click(); time.sleep(.5); print('reopened:',sec()[:80])
  new('ashlands'); G().get_by_role('button',name='Words to know').click(); time.sleep(.3); print(sec()[-900:]); G().get_by_role('button',name='Hide this guide').click(); time.sleep(.3); print('hidden',sec(),g.get_by_role('button',name='Show the get started guide').count()); g.get_by_role('button',name='Show the get started guide').click(); time.sleep(.4)
  G().get_by_role('button',name='Set it up myself').click(); time.sleep(.4); print('planner',g.locator('#console-body h2').first.inner_text())
  g.set_viewport_size({'width':380,'height':800}); g.locator('#console-nav').get_by_text('Situation').click(); time.sleep(.5); print('overflow',g.evaluate('document.documentElement.scrollWidth')); g.screenshot(path='/home/claude/g_phone.png'); print('ERR',errs)
finally: srv.terminate()
