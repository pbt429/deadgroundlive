import re
s=open('/home/claude/drive3.py').read()
i=s.index("  go(bt('Insert spy')"); j=s.index("  # order elsewhere")
s=s[:i]+"""  K=lambda:go(bt('Task detachment, Kidnap'),'kidnap')
  K(); go(bt('Interrogate').first,'interrogate'); K(); K(); go(bt('Demand ransom').first,'ransom'); go(bt('Pay $').first,'pay')
"""+s[j:]
exec(s)
