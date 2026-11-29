import os,json,math
from statistics import median as M
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(I) if x[-3:]=='.in'][0]
d=json.load(open(I+'/'+f));t=d['timestamps'];v=d['values']
y=list(map(math.log,v))
s=sorted(y);e=s[len(s)//2];g=0;h=0
for a,b in zip(s,s[1:]):
 if b<=e and b-a>g:g=b-a;h=(a+b)/2
L=[t[i] for i,x in enumerate(y) if x<=h];U=[t[i] for i,x in enumerate(y) if x>h]
p=g>=.3 and (U and L and U[0]<L[len(L)//2]<U[-1] or g>1.5)
A=[(t[i],y[i]) for i in range(len(t)) if not p or y[i]>h]
T=[a for a,_ in A];Y=[b for _,b in A];n=len(Y)
lab='insufficient_data';on=None
if n>=15 and T[-1]-T[0]>=14:
 F=[sorted(([Y[0]]+Y+[Y[-1]])[j:j+3])[1] for j in range(n)]
 S=sum(F);b=None;c=sum(F[:6])
 for k in range(6,n-6):
  q=c*c/k+(S-c)*(S-c)/(n-k)-S*S/n
  if b is None or q>b[0]:b=(q,k,c/k,(S-c)/(n-k))
  c+=F[k]
 q,k,m1,m2=b;D=m2-m1
 P=M(F[:max(1,n//4)]);R=M(F[-max(1,n//4):]);E=M(F[-max(7,n//5):]);pr=M(F[:k])
 pk=max(F[k:]);el=[z for z in F[k:] if z>pr+.25]
 if pk-pr>.35 and E-pr<.35 and pk-E>.25 and len(el)>=6:lab='spike_recovery'
 elif R-P>.5 and E-M(F[k:(k+n)//2])>.15 and E-pr>.35:lab='sustained_rise'
 elif D>.15:lab='step_stable'
 else:lab='no_change'
 if lab!='no_change':
  if k<6 or T[k-1]-T[0]<10 or n-k<7 or T[-1]-T[k]<14:lab='insufficient_data';on=None
  else:
   th=P+.25 if lab=='sustained_rise' else P+min(.25,.5*abs(D))
   j=None
   for z in range(max(0,k-25),min(n-2,k+3)):
    if F[z]>th and M(F[z:z+3])>th:j=z;break
   on=T[k] if j is None else (T[0] if j==0 else (T[j-1]+T[j])/2)
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'label':lab,'onset_time':on}))
