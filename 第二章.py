"""
n=int(n)
if n%2==0:
    print("yes")
else:
    print("no")


a=input("a=")
b=input("b=")
a=float(a)
b=float(b)
if a>b:
    c=a
else:
    c=b
"""
import math
from sys import exception

'''m=float(input("m="))
if m<0 or m>100:
    print("meiyourenleile")
elif m>=90 and m<=100:
    print("youxiu")
elif m>=80 and m<90:
    print("lianghao")
elif m>=70 and m<80:
    print("jige")
elif m<=60:
    print("bjg")
else:
    print("6")
a=input("a=")
b=input("b=")
c=input("c:")
a=float(a)
b=float(b)
c=float(c)
if a!=0:
    d=b*b-4*a*c
    if d>0:
        d=math.sqrt(d)
        x1 = (-b + d) /(2 * a)
        x2 = (-b - d) /(2 * a)
        print("x1=", x1, "x2=", x2)
    elif d == 0:
        print("x1,x2=", -b / 2 / a)
    else:
        print("无实数解")
else:
    print("不是一元二次函数")
import math
n=input()
n=int(n)
s=0
m=1
while m<=n:
    s=s+m
    m=m+1
print(s)s=0
i=0
while i<10:
    m=input("第"+str(i+1)+"个成绩：")
    m=float(m)
    s=s+m
    i=i+11
print("平均成绩:",s/10)
#输入 p
p=0
while p<=0:
    p=input("被除数")
    p=int(p)
q=0
while q<=0:
    q=input("除数")
    q=int(q)
n=0
while n<=0:
    n=input("小数点后几位")
    n=int(n)
s=str(p//q)
r=p%q
if r!=0:
    s=s+"."
i=0
while r!=0 and i<n:
    r=10*r
    s=s+str(r//q)
    i=i+1
    r=r%q
print("%d/%d=%f"%(p,q,p/q))
print("%d/%d=%s"%(p,q,s))
'''
'''
i=0
while i<4:
    print(i)
    i=i+1
print(i)
'''
'''
i=0
while i<4:
    print(i)
    if i % 2==1:
        break
    i=i+1
print("last:",i)
'''

'''
n=int(input("n="))
m=2
while m<n:
    if n%m ==0:
        break
    m=m+1
if m==n:
    print("是它的质数")
else:
    print("不是它的质数")

n=int(input("n="))
for d in range(2,n):
   if n%d==0:
    break
if d==n:
    print(n,"is a prime")
else:
    print(n,"is not a prime")'''












'''
a=int(input("a="))
b=int(input("b="))
if a>b:
    c=a
else:
    c=b
m=a*b
while c<m:
    if c%a==0 and c%b==0:
        break
    c=c+1
print(c)'''



'''
a=int(input("a="))
b=int(input("b="))
if a>b:
    c=b
else:
    c=a
while c>=1:
    if a%c==0 and b%c==0:
        break
    c=c-1
print(c)'''


'''
a=0
while a<=0 or a>=10:
    a=input("Enter a[1,9]:")
    a=int(a)
n=0
while n<=0:
    n=input("Enter n:")
    n=int(n)
m=0
s=0
for i in range(n):
    m=10 * m+a
    s=s + m
    if i<n-1:
        print(m,end="+")
    else:
         print(m,end="=")
print(s)'''

'''
for i in range(5):
    print(i)
    i=i+1

for i in range(5):
    print(i)'''



'''
m=int(input("m="))
b=m//2
c=0
b1=0
c1=0
while b>0:
    c=c+b
    b1=b1+b
    c1=c1+b
    print("这次喝掉%d瓶啤酒,总计%d瓶啤酒"%(b,c1))
    b = 0
    print(" (%d瓶啤酒,%d个盖子,%d瓶子)"%(b,c,b1))
    if c>=4:
        print("%d个瓶盖换%d瓶啤酒"%(c-c % 4,c//4))
        b =b + c // 4
        c = c % 4
    if b1>=2:
        print("%d个瓶子换%d瓶啤酒" % (b1-b1 % 2,b1//2))
        b = b+b1//2
        b1=b1%2
    print("(%d瓶啤酒,%d个盖子,%d个瓶子)"%(b,c,b1))
print("总计喝掉%d瓶啤酒,剩下%d盖子和%d个瓶子"%(c1,c,b1))'''
'''
for i in range(1,10):
    for j in range(1, i + 1):
        print(i, "*", j, "=", i * j, "", end="")
    print()'''
'''
c=0
for n in range(1,101):
    flag = 1
    for m in range(2,n):
        if n% m==0:
            flag=0
            break
    if flag == 1:
        print("%5d" % n, end="")
        c+=1
        if c%5==0:
            print()'''


'''
for i in range(1,9):
    for j in range(1,9):
        for k in range(1,9):
            if i!=j and i!=k and j!=k:
                print(i,j,k)'''
'''
c=0
for i in range(1,4):
    for j in range(1,4):
        for k in range(1,4):
            if i != j and i != k and j != k:
                print(i, j, k)
                c=c+1
print(c)'''
'''
i=1
while i<=3:
    j=1
    print()
    while j<=3:
        print(i,j)
        if j%2==0:
            break
        j=j+1
i=i+1
print()
'''


'''
for i in range(1,10):
    for j in range(2* i+1):
        print("*",end=" ")
    print()'''
'''
n=input("Enter an integer:")
n=int(n)
first=True
print(n,end="")
i=2
while i<=n:
    while n% i==0:
        if first:
            print("=",i,end="")
            first=False
        else:
            print("*",i,end="")
        n=n//i
    i=i+1'''
'''
import math
n=input("Enter:")
n=float(n)
print(math.sqrt(n))
print("done")'''


'''
import math
n=input("Enter:")
try:
    n=float(n)
    print(math.sqrt(n))
    print("done")
except Exception as err:
    print(err)
print("End")'''
'''
n=input("输入")
print("输入")
try:
    print("再次")
    n=0/0
    print("9899")
except Exception as ad:
    print("ad")
print("报错")'''
'''
import math
while True:
    try:
        n=input("Enter:")
        n=int(n)
        if n<0:
            raise Exception("整数为负数")
        print(math.sqrt(n))
        print("done")
        break
    except Exception as e:
        print("输入错误:",e)'''

'''
try:
    Name=in
    put("姓名：")
    if Name.strip()=="":
        raise Exception("无效姓名")
    Gender=input("性别：")
    if Gender!="男" and Gender!="女":
        raise Exception("无效性别")
    Age=input("年龄:")
    Age=float(Age)
    if Age<18 or Age>100:
        raise Exception("无效年龄")
    print("Name,Gender,Age")
except Exception as e:
    print(e)'''
'''
while True:
    n=input("输入6以上的偶数：")
    n=int(n)
    if n%2==0 and n>=6:
        break
    print("傻逼看不懂字吗")
maxp=n//2
p=2
while p<=maxp:
    flag=True
    for i in range(2,p):
        if p%i==0:
            flag=False
            break
    if flag:
        q=n-p
    for i in range(2,q):
        if q%i==0:
            flag=False
            break
    if flag:
        print(n,"=",p,"+",q)
    p=p+1
print("done")'''
'''
import math
a=int(input("输入一个数a"))
b=int(input("输入一个数b"))
c=int(input("输入一个数c"))
delta=(b**2)-(4*a*c)
if delta<0:
    print("无实数根")
else :
    x1 = (-b + math.sqrt(delta)) / (2 * a)
    x2 = (-b - math.sqrt(delta)) / (2 * a)
    print("x1=", x1)
    print("x2=", x2)'''
'''
m=0
for i in range(5):
    n = input("输入")
    if n=="0":
        m=m+1
        break
print("字符0出现了:",m,"次")'''



'''
while True:
    try:
        a = input("输入一个数字")
        b = input("输入一个数字")
        num1=int(a)
        num2=int(b)
        if num1>num2:
            print(a)
            break
        else:
            print(b)
            break
    except Exception as e:
        print("输入错误，必须输入整数！")'''









