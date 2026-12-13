import glob as G
f=G.glob('/input/*')[0]
a=open(f).read().split();o='';i=1
while a[i:]:
 r,c=map(int,a[i:i+2]);i+=2;g='#'*c+'#'.join(a[i:i+r])+'#'*c+'#';i+=r;c+=1;d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-c,x+c:
   if y not in d and g[y]!='#':d[y]=d[x]+1;q+=y,
 o+=str(d.get(g.find('E'),-1))+'\n'
open('/output/'+f[7:],'w').write(o)
