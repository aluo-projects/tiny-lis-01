import glob,bisect
f=glob.glob('/input/*')[0]
a=[*map(int,open(f).read().split())]
i=1;s=''
for _ in[0]*a[0]:
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:
  j=bisect.bisect_left(d,x);d[j:j+1]=x,
 i+=n;s+='%d\n'%len(d)
open('/output/'+f[7:-2]+'out','w').write(s)
