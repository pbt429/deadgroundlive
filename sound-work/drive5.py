s=open('/home/claude/drive3.py').read()
i=s.index("  tab('Intelligence')\n"); j=s.index("finally:")
s=s[:i]+"""  L()
  for k in range(3):
    tab('Dead ground'); q=body.get_by_role('button',name='Send expedition',exact=False).nth(k); q.focus(); g.keyboard.press('Enter'); time.sleep(1.2); print('send',L(),S()); time.sleep(6); print('   still quiet',L()); time.sleep(19); print('   back',L())
  T=lambda n:g.get_by_role('button',name=n,exact=True)
  for n in ['Expedition comes back','Expedition finds nothing','Expedition is lost','A lot at once']: T(n).click(); time.sleep(12); print(n,L())
  T('Quiet night, clears the news').click(); time.sleep(2); g.wait_for_selector('#st-panel'); time.sleep(1); T('Expedition is lost').click(); time.sleep(6); L(); T('Hear your officer').click(); time.sleep(1); print('officer',L())
  print('ERR',errs)
"""+s[j:]
exec(s)
