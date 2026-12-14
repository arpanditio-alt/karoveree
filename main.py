import bisect,glob
f,=glob.glob('/input/*');d=map(int,open(f).read().split());o=open('/output'+f[6:-2]+'out','w');next(d)
for n in d:
 t=[]
 while n:n-=1;x=next(d);j=bisect.bisect(t,x-1);t[j:j+1]=x,
 print(len(t),file=o)
