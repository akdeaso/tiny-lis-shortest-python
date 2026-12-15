import bisect,glob
e,=glob.glob('/input/*')
t=open(e.replace('in','out'),'w')
for e in[*open(e)][2::2]:
 n=[]
 for e in map(int,e.split()):i=bisect.bisect_left(n,e);n[i:i+1]=e,
 print(len(n),file=t)