'''
def hello():
    print("hello")
res=hello()
print(res)'''
from pickletools import string1

'''
def m(a,b):
    c=a
    if b>a:
        c=b
    return c
a=input()
b=input()
c=input()
a=float(a)
b=float(b)
c=float(c)
d=m(a,b)
e=m(d,c)
print(e)'''


'''
def s1(m):
    s=0
    for p in range(m+1):
        s=s+p
    return s

m=9
s=s1(m)
print(s)'''
'''
def A(x):
    global y
    y = 0
    x = 0

def B(x):
    global y
    y = 10
x=1
y = 5
A(x)
B(y)
print(y,x)'''
'''
def q():
    global w
    global e
    w=input("省份：")
    e=input("城市")
def s():
    print("省份："+w+ "城市:"+e)

w=""
e=""
q()
s()'''
'''
def h(m):
    s=0
    for p in range(1,m+1):
        s=s+p
    return s
def h1(n):
    s=0
    for p in range(1,n+1):
        s=s+h(p)
    return s
n=int(input("n="))
print("总和是",h1(n))'''
'''
def i(m):
    for i in range(2,m):
        if m%i==0:
            return 0
    return 1
n=int(input("n="))
for p in range(2,n+1):
    if n%p==0 and i(p)==1:
        print(p)'''

def i(m):
    for n in range(2,m):
        if m%n==0:
            return 0
    return 1
for n in range(6,101,2):
    for p in range(3,n+1,2):
        q=n-p
        if i(q) and i(p):
            print(n,"=",p,"+",q)
            break

























