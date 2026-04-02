import random
H,W=5,21
d=[(0,-1),(-1,0),(0,1),(1,0)]
def g(s,xs):
 while 1:
  x=random.randint(0,W-1);y=random.randint(0,H-1)
  if(x,y)not in s and(x,y)not in xs:return(x,y)
while True:
 i=input("1: 5/2/1/3 (U/D/L/R)\n2: 8/2/4/6 (U/D/L/R)\n> ").strip()
 if i=='2':m={'8':0,'4':1,'2':2,'6':3}
 else:m={'5':0,'1':1,'2':2,'3':3}
 s=[(0,2),(1,2),(2,2)]
 xs=[]
 def win():
  if len(s)+len(xs)>=H*W:
   print('\n'*4+'You win!\n')
   raise EOFError
 f=g(s,xs);c=0;r=3
 def p():
  print('\n'*4,end='')
  print('Score: %d'%c)
  a=[[' ']*W for _ in range(H)]
  for x,y in s[:-1]:a[y][x]='#'
  hx,hy=s[-1];a[hy][hx]={0:'A',1:'<',2:'V',3:'>'}[r]
  for x,y in xs:a[y][x]='X'
  a[f[1]][f[0]]='@'
  for l in a:print(''.join(l))
 p()
 history=[]
 try:
  while 1:
   i=input().strip()
   if i=='0':
    if history:s,xs,f,c,r=history.pop();p()
    continue
   history.append((s[:],xs[:],f,c,r))
   if len(history)>10:history.pop(0)
   if i in m:
    n=m[i]
    if d[n][0]!=-d[r][0]or d[n][1]!=-d[r][1]:r=n
   x,y=s[-1];dx,dy=d[r];nx,ny=x+dx,y+dy
   ate=0
   if(nx,ny)==f:
    ate=1;c+=1;s.append((nx,ny))
    if len(s)+len(xs)<H*W:f=g(s,xs)
    else:win()
   elif(nx,ny)in xs:
    ate=2;c+=2;s.append((nx,ny));xs.remove((nx,ny))
    win()
   else:
    s.append((nx,ny));s.pop(0)
   if not(0<=nx<W and 0<=ny<H)or(nx,ny)in s[:-1]:print('\n'*4+'Game Over!\n');break
   if random.random()<0.03:
    if len(s)>0:
     t=s[0];s.pop(0)
     if len(s)==0:print('\n'*4+'Game Over!\n');break
     if t not in s and t!=f and t not in xs and len(s)+len(xs)<H*W:
      xs.append(t)
     win()
   if ate:
    if random.random()<0.001:
     nl=len(s)//2
     if nl<1:print('\n'*4+'Game Over!\n');break
     removed=s[:len(s)-nl]
     s=s[-nl:]
     for t in removed:
      if random.random()<0.2 and t not in s and t!=f and t not in xs and len(s)+len(xs)<H*W:
       xs.append(t)
     win()
   win()
   p()
 except EOFError:pass
 input("\nPress EXE to restart...")
