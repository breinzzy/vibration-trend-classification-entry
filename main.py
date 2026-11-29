import os,json,math
I='/input/';f=os.listdir(I)[0];t,v=json.load(open(I+f)).values()
y=list(map(math.log,v));s=sorted(y);m=len(y)//2;g,h=max((b-a,a)for a,b in zip(s[:m],s[1:m+1]))
p=g>.3 and(min(y[:m])<=h and min(y[m:])<=h or g>1.5)
T,Y=zip(*[(a,b)for a,b in zip(t,y)if not p or b>h]);n=len(Y);L='insufficient_data';o=None
if n>14 and T[-1]-T[0]>=14:
 S=sum(Y);b=0,0,0,0;c=sum(Y[:6])
 for k in range(6,n-6):b=max(b,(c*c/k+(S-c)**2/(n-k),k,c/k,(S-c)/(n-k)));c+=Y[k]
 q,k,m1,m2=b;w=n//4;P,R=sum(Y[:w])/w,sum(Y[-w:])/w;K=max(Y[k:]);L='no_change'
 if K-P>.35 and R-P<.35 and K-R>.25 and sum(z>P+.25 for z in Y[k:])>5:L='spike_recovery'
 elif R-P>.5 and R-sum(Y[k:k+w])/w>.15:L='sustained_rise'
 elif m2-m1>.15:L='step_stable'
 if L[0]!='n':
  if T[-1]-T[k]<14:L='insufficient_data'
  else:j=next((z for z in range(max(1,k-25),k+3)if Y[z]>P+.25<Y[z+1]),k);o=(T[j-1]+T[j])/2
json.dump(dict(label=L,onset_time=o),open('/output/'+f[:-3]+'.out','w'))
