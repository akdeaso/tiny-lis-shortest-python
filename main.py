import glob,bisect
f,=glob.glob('/input/*')
w=open(f.replace('in','out'),'w')
for l in[*open(f)][2::2]:
 d=[]
 for x in map(int,l.split()):d[(j:=bisect.bisect(d,x-1)):j+1]=x,
 print(len(d),file=w)