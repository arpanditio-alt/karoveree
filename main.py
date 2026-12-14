import bisect,glob
f,=glob.glob('/input/*');next(d:=map(int,open(f).read().split()));o=open('/output'+f[6:-2]+'out','w')
for n in d:
 f=[]
 while n:n-=1;x=next(d);j=bisect.bisect(f,x-1);f[j:j+1]=x,
 print(len(f),file=o)
