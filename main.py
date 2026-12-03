import json as j,glob,re
f=lambda s:re.findall(r'\w+',s)
g=lambda w:w[0].isupper()
p=glob.glob('/input/*')[0]
n,m,h,s=j.load(open(p)).values()
a={w.lower()for w in f(s)if w[2:]}
r=[];c=0
for t in h:
 if t[0]=='u':
  u=f(t[6:])
  if {w.lower()for w in u if w[2:]}&a:r+=[w for w in u if g(w)and w not in r]
 else:c=t[11:]
M='hap yay sad sorry tir nap anx breathe ang vent exc thrilling lon company bor game'.split()
o=f'Oh {n}, {M[M.index(m[:3])+1]}! I remember '+', '.join(r)+'.'
if c and f(o.lower())==f(c.lower()):o+=' again'
open('/output/'+p[7:-3]+'.out','w').write(j.dumps({'reply':o,'remember':[w for w in f(s)if g(w)][:10]}))
