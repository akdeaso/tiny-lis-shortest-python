import bisect,glob
a,=glob.glob('/input/*')
c=open(a.replace('in','out'),'w')
for y in[*open(a)][2::2]:
 b=[]
 for n in map(int,y.split()):b[(x:=bisect.bisect(b,n-1)):x+1]=n,
 print(len(b),file=c)