import os
from bisect import bisect_left as B
e=os.environ.get
i=e('MAKEFUN_INPUT_DIR','/input')
o=e('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
a=[*map(int,open(i+'/'+f).read().split())]
r=''
p=1
while p<len(a):
 n=a[p];p+=1
 t=[]
 for x in a[p:p+n]:
  j=B(t,x)
  try:t[j]=x
  except:t.append(x)
 p+=n
 r+=str(len(t))+'\n'
open(o+'/'+f[:-3]+'.out','w').write(r)
