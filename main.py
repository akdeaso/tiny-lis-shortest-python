import glob,bisect
f,=glob.glob('/input/*')
i=map(int,open(f).read().split())
for _ in[0]*next(i):
 d=[]
 for _ in[0]*next(i):x=next(i);d[(j:=bisect.bisect_left(d,x)):j+1]=x,
 print(len(d),file=open('/output/'+f[7:-2]+'out','a'))
