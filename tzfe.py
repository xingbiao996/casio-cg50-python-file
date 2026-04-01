import random
b=[[0]*4 for _ in range(4)]
s=0
def m(l):
 n=[x for x in l if x]
 p=0
 i=0
 while i<len(n)-1:
  if n[i]==n[i+1]:
   n[i]*=2
   p+=n[i]
   if random.random()<0.01:
    n[i]*=2
   del n[i+1]
  i+=1
 n+=[0]*(4-len(n))
 return n,p,l!=n
def l(b):
 p=0
 c=0
 for i in range(4):
  b[i],q,d=m(b[i])
  p+=q
  c=c or d
 return b,p,c
def r(b):
 p=0
 c=0
 for i in range(4):
  b[i]=b[i][::-1]
  b[i],q,d=m(b[i])
  b[i]=b[i][::-1]
  p+=q
  c=c or d
 return b,p,c
def t(b):
 return list(map(list,zip(*b)))
def u(b):
 b=t(b)
 b,p,c=l(b)
 b=t(b)
 return b,p,c
def d(b):
 b=t(b)
 b,p,c=r(b)
 b=t(b)
 return b,p,c
def a(b):
 z=[]
 for i in range(4):
  for j in range(4):
   if b[i][j]==0:
    z.append((i,j))
 if z:
  i,j=random.choice(z)
  if random.random()<0.9:
   b[i][j]=2
  else:
   b[i][j]=4
def g(b):
 for i in range(4):
  for j in range(4):
   if b[i][j]==0:
    return 0
   if j<3 and b[i][j]==b[i][j+1]:
    return 0
   if i<3 and b[i][j]==b[i+1][j]:
    return 0
 return 1
def w(b):
 for i in range(4):
  for j in range(4):
   if b[i][j]==2048:
    return 1
 return 0
a(b)
a(b)
while 1:
 print('\n\n\n\n\n')
 win=w(b)
 if win:
  print('Score:{}  You win!'.format(s))
 else:
  print('Score:{}'.format(s))
 for x in b:
  row=''
  for v in x:
   if v:
    row+='{:4}'.format(v)
   else:
    row+='    '
  print(row)
 i=input().lower()
 if i=='5':
  b,p,c=u(b)
 elif i=='2':
  b,p,c=d(b)
 elif i=='1':
  b,p,c=l(b)
 elif i=='3':
  b,p,c=r(b)
 else:
  continue
 if c:
  s+=p
  a(b)
 if g(b):
  print('\n\n\n\n\n')
  print('Game Over\nScore:{}'.format(s))
  break