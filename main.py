import os
E=os.getenv
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output');n=os.listdir(I)[0]
t=open(I+'/'+n).read().split();p=1;a=''
while p<len(t):
 r,w=map(int,t[p:p+2]);p+=2;w+=1
 g='#'*w+'#'.join(t[p:p+r])+'#'*w;p+=r
 e=g.find('E');d=0;s=f={g.find('S')}
 while f and{e}-f:
  f={z for x in f for y in(1,-1,w,-w)if g[z:=x+y]!='#'and z not in s};s|=f;d+=1
 a+=f'{d if e in f else-1}\n'
open(O+'/'+n[:-2]+'out','w').write(a)
