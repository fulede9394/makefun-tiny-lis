from bisect import*
f=open
from os import*
n=listdir('/input')[0]
d=map(int,f('/input/'+n).read().split())
o=[]
for _ in range(next(d)):
 t=[]
 for x in[next(d)for _ in range(next(d))]:
  i=bisect_left(t,x);t[i:i+1]=[x]
 o+=len(t),
makedirs('/output',exist_ok=1)
print(*o,sep='\n',file=f('/output/'+n[:-3]+'.out','w'))
