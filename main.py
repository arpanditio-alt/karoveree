import bisect,os
f,=os.listdir('/input');d=map(int,open('/input/'+f).read().split());w=open('/output/'+f[:-2]+'out','w').write
next(d)
for n in d:
 t=[]
 while n:n-=1;j=bisect.bisect_left(t,x:=next(d));t[j:j+1]=x,
 w(f'{len(t)}\n')