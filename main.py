import os
from bisect import*
i=os.getenv('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(i)[0]
d=[*map(int,open(i+'/'+f).read().split())]
w=open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w')
d.pop(0)
while d:
 n=d.pop(0);a=[]
 for x in d[:n]:
  j=bisect(a,x-1);a[j:j+1]=x,
 d[:n]=[];print(len(a),file=w)