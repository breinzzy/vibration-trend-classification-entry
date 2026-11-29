import os,json,math
M=lambda a:sorted(a)[len(a)//2]
I=os.getenv('MAKEFUN_INPUT_DIR')or'/input';O=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output'
f=os.listdir(I)[0]
d=json.load(open(I+'/'+f));t,v=d['timestamps'],d['values']
y=list(map(math.log,v))
s=sorted(y);e=M(y);g=0;h=0
for a,b in zip(s,s[1:]):
 if b<=e and b-a>g:g=b-a;h=(a+b)/2
m=len(y)//2
p=g>=.3 and (any(x<=h for x in y[:m]) and any(x<=h for x in y[m:]) or g>1.5)
A=[(a,b) for a,b in zip(t,y) if not p or b>h]
T,Y=zip(*A);n=len(Y)
lab='insufficient_data';on=None
if n>=15 and T[-1]-T[0]>=14:
 G=[Y[0],*Y,Y[-1]];F=[sorted(G[j:j+3])[1] for j in range(n)]
 S=sum(F);b=[0]*4;c=sum(F[:6])
 for k in range(6,n-6):
  q=c*c/k+(S-c)**2/(n-k)
  if q>b[0]:b=q,k,c/k,(S-c)/(n-k)
  c+=F[k]
 q,k,m1,m2=b;D=m2-m1
 w=n//4;P,R=M(F[:w]),M(F[-w:])
 pk=max(F[k:])
 if pk-P>.35 and R-P<.35 and pk-R>.25 and sum(z>P+.25 for z in F[k:])>=6:lab='spike_recovery'
 elif R-P>.5 and R-M(F[k:k+w])>.15:lab='sustained_rise'
 elif D>.15:lab='step_stable'
 else:lab='no_change'
 if lab!='no_change':
  if T[k-1]-T[0]<10 or n-k<7 or T[-1]-T[k]<14:lab='insufficient_data';on=None
  else:
   th=P+.25;j=k
   for z in range(max(0,k-25),k+3):
    if F[z]>th and F[z+1]>th:j=z;break
   on=(T[j-1]+T[j])/2 if j else T[0]
open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'label':lab,'onset_time':on}))
