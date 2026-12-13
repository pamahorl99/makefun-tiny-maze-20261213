import os;n,=os.listdir(i:=os.getenv('MAKEFUN_INPUT_DIR'));o=open(os.getenv('MAKEFUN_OUTPUT_DIR')+'/'+n[:-2]+'out','w');t=open(i+'/'+n).read().split()[1:][::-1]
while t:
 R=int(t.pop());w=int(t.pop())+1;g='#'.join(t.pop()for _ in[0]*R)+'#'*w;d={g.index('S'):0};q=[*d]
 for p in q:
  for x in(p-1,p+1,p-w,p+w):
   if g[x]!='#'and x not in d:d[x]=d[p]+1;q+=x,
 print(d.get(g.index('E'),-1),file=o)