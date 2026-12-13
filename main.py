import os
g=lambda k:os.getenv(f'MAKEFUN_{k}_DIR','/'+k.lower())+'/'
i,=os.listdir(d:=g('INPUT'));q=open(g('OUTPUT')+i[:-2]+'out','w')
for b in open(d+i).read().split(' ')[1:]:
 w=int(b.split()[0])+1;b+='#'*w;s=0;f=p={b.index('S')};e=b.index('E')
 while f and e not in f:f,p={x+d for x in f for d in(-1,1,-w,w)if b[x+d]in'.SE'}-p,f;s+=1
 print(s if f else-1,file=q)