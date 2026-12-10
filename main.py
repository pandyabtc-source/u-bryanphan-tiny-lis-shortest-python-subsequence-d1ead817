import bisect,glob
f,=glob.glob('/input/*')
o=open(f'/output{f[6:-2]}out','w')
_,*a=map(int,open(f).read().split())
while a:
 n,*a=a;d=[]
 for x in a[:n]:i=bisect.bisect(d,x-1);d[i:i+1]=x,
 a=a[n:];print(len(d),file=o)