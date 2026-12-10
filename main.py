import os,sys
from bisect import*
p=os.listdir('/input')[0];g=iter(open('/input/'+p).read().split())
sys.stdout=open('/output/'+p[:-2]+'out','w')
for _ in range(int(next(g))):
 d=[]
 for x in [int(next(g))for _ in range(int(next(g)))]:j=bisect_left(d,x);d[j:j+1]=x,
 print(len(d))
