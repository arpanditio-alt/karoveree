from bisect import*
import glob
f,=glob.glob('/input/*');d=[*map(int,open(f).read().split())];w=open('/output/'+f[7:-2]+'out','w').write;i=1
while d[i:]:
 n=d[i];i+=n+1;t=[]
 for x in d[i-n:i]:j=bisect_left(t,x);t[j:j+1]=x,
 w(f'{len(t)}\n')