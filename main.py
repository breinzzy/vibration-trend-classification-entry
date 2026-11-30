import os,json,math
I='/input/';f=os.listdir(I)[0];t,v=json.load(open(I+f)).values()
y=list(map(math.log,v));s=sorted(y);m=len(y)//2;g,h=max((b-a,a)for a,b in zip(s[:m],s[1:m+1]))
p=g>.3
T,Y=zip(*[(a,b)for a,b in zip(t,y)if not p or b>h]);n=len(Y);L='insufficient_data';o=None
if n>14 and T[-1]-T[0]>=14:
 M=sum(Y)/n;C=0;k=0;K=0
 for i,z in enumerate(Y):
  C+=z-M
  if C<K:K=C;k=i
 w=n//4;P,R=sum(Y[:w])/w,sum(Y[-w:])/w;L='no_change'
 if max(Y[k:])-P>.35 and R-P<.35:L='spike_recovery'
 elif R-P>.5 and R-sum(Y[k:k+w])/w>.15:L='sustained_rise'
 elif sum(Y[k:])/(n-k)-sum(Y[:k])/k>.15:L='step_stable'
 if L[0]>'n':
  if T[-1]-T[k]<14:L='insufficient_data'
  else:j=next((z for z in range(max(1,k-25),k+3)if Y[z]>P+.25<Y[z+1]),k);o=(T[j-1]+T[j])/2
json.dump(dict(label=L,onset_time=o),open('/output/'+f[:-2]+'out','w'))
