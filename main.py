from bisect import*
import os
f=os.listdir('/input')[0]
i=map(int,open('/input/'+f).read().split())
w=open('/output/'+f[:-2]+'out','w')
for _ in[0]*next(i):
 d=[]
 for _ in[0]*next(i):
  x=next(i);d[(j:=bisect_left(d,x)):j+1]=[x]
 print(len(d),file=w)
