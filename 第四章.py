#
# def com(a,b):
#     m=len(a)
#     n=len(b)
#     if m>n:
#         s=n
#     else:
#         s=m
#     for i in range(s):
#         if a[i]>b[i]:
#             return 1
#         elif a[i]<b[i]:
#             return -1
#     if m==n:
#         return 0
#     elif n<m:
#         return 1
#     else:
#         return -1
#
#
# def com(a, b):
#     m = len(a)
#     n = len(b)
#
#     s = min(m, n)
#
#     print("开始比较:")
#     print("a =", a)
#     print("b =", b)
#     print("----------------")
#
#     # 逐个元素比较
#     for i in range(s):
#         print(f"第 {i+1} 次比较: a[{i}]={a[i]}  vs  b[{i}]={b[i]}")
#
#         if a[i] > b[i]:
#             print(f"{a[i]} > {b[i]}，所以 a 大于 b")
#             return 1
#
#         elif a[i] < b[i]:
#             print(f"{a[i]} < {b[i]}，所以 a 小于 b")
#             return -1
#
#         else:
#             print(f"{a[i]} == {b[i]}，继续比较")
#
#     print("----------------")
#     print("前面的元素都相同")
#
#     # 如果全部相同，比较长度
#     if m == n:
#         print("两个长度相同，所以相等")
#         return 0
#
#     elif m > n:
#         print("a 的长度更长，所以 a 大于 b")
#         return 1
#
#     else:
#         print("b 的长度更长，所以 a 小于 b")
#         return -1
#
#
# # 测试
# a=input()
# b=input()
#
# result = com(a, b)
#
# print("----------------")
# print("最终结果:", result)
#
# if result == 1:
#     print("结论: a > b")
# elif result == -1:
#     print("结论: a < b")
# else:
#     print("结论: a == b")
#
#
# s=input()
# c=0
# for i in range(len(s)):
#     if s[i]=="a":
#         c+=1
#     if s[i]>="A" and s[i]<="Z":
#         c+=1
# print(c)
#
#
# s=input()
# c=0
# C=0
# S=0
# for i in range(len(s)):
#     if s[i]>="A" and s[i]<="Z":
#         c+=1
#     elif s[i]>="a" and s[i]<="z":
#         C+=1
#     elif s[i]>="0"and s[i]<="9":
#         S+=1
# print(c)
# print(C)
# print(S)
# import symbol
#
# from gettext import find
import abc
from pip._internal.commands import show

# def a(s):
#     c=""
#     for i in range (len(s)-1):
#         c+=s[i]
#     return c
# def b(s):
#     c=""
#     for i in range (len(s)-1,-1,-1):
#         c+=s[i]
#     return c
# print(a("hello"))
# print(b("world"))

# def ts(s):
#     t=""
#     i=0
#     j=len(s)-1
#     while i<=j and s[i]==" ":
#         i+=1
#     while i<=j and s[j]==" ":
#         j-=1
#     for k in range(i,j+1):
#         t=t+s[k]
#     return t
# s=input()
# print(s,"length=",len(s))
# t=ts(s)
# print(t,"length=",len(t))

# def myToUpper(s):
#     t = ""
#
#     for i in range(len(s)):
#         if s[i] >= "a" and s[i] <= "z":
#             t=t+chr(ord("A")+ord(s[i])-ord("a"))
#         else:
#             t = t + s[i]
#
#     return t
#
#
# def myToLower(s):
#     t = ""
#
#     for i in range(len(s)):
#         if s[i] >= "A" and s[i] <= "Z":
#             t=t+chr(ord("a")+ord(s[i])-ord("A"))
#         else:
#             t = t + s[i]
#
#     return t
#
#
# s = input("Enter a string: ")
#
# print("myToUpper:", myToUpper(s))
# print("myToLower:", myToLower(s))


# s = input()
#
# t = s.upper()
#
# print(t)




# def my(s,start,length):
#     m=len(s)
#     if start>=length:
#         return ""
#     t=""
#     i=start
#     while i<length+start and i<m:
#         t=t+s[i]
#         i=i+1
#     return t
# s="abcdefghijk"
# print("myToUpper:", my(s,2,4))
# print("myToLower:", my(s,2,24))

#
# def r(s):
#     t=""
#     for i in range (len(s)-1,-1,-1):
#         t=t+s[i]
#     return t
# def r2(s):
#     t=r(s)
#     if s==t:
#         return 1
#     else:
#         return 0
# s=input()
# if r2(s)==1:
#     print("对称")
# else:
#     print("不对称")
#  S="1231432149817Y4182DSihjOHFOIUH"
# j = S.find("123")
#  o=S.find("HF")
#  a=S.rfind("123")
# s=S.endswith("UH")
# e=S.startswith("123")
# x=S.index("UH")
# print(j,o,a,s,e,x)
# q=("  q w er    ")
# a=q.lstrip()
# s=q.rstrip()
# d=q.strip()
# print(a)
# print(s)
# print(d)
# r=(  "  l like gaomu    "  )
# q=r.split()
# w=r.split("lik")
# s=r.split("g")
# print(w)
# print(q)
# print(s)
# e=r.lower()
# t=r.upper()
# print(e)
# print(t)
# def m(s,t):
#     i=s.find(t)
#     if i==0:
#         return True
#     else:
#         return False
# print(m("python", "py"))

# def m(s,t):
#     i=s.rfind(t)
#     if i>=0 and i==len(s)-len(t):
#         return True
#     else:
#         return False
# print(m("python", "py"))
# def m(s):
#     t=""
#     for i in range (len(s)):
#         if s[i]>='a' and s[i]<='z':
#             t=t+chr(ord("A")+ord(s[i])-ord('a'))
#         else:
#             t=t+s[i]
#     return t
# s="ASDJHOIsaoihdoiq"
# a=s.lower()
# b=m(s)
# print(a)
# print(b)

# def z(s):
#     i=0
#     f=len(s)-1
#     while i<=f and s[i]==" ":
#         i+=1
#     while f>=i and s[f]==" ":
#         f-=1
#     return s[i:f+1]
# s="     ar          "
# a=z(s)
# b=s.strip()
# print(a,len(a))
# print(b,len(b))



# def main(s,abcd):
#     i=s.find(abcd)
#     t=[]
#     while i>=0:
#         w=s[0:i]
#         t.append(w)
#         s=s[i+len(abcd):]
#         i=s.find(abcd)
#     t.append(s)
#     return t
# s="abcacbacbacbacbacbac"
# a=s.split("ab")
# b=main(s,"ab")
# print(a)
# print(b)
#
# def main(s,t):
#     m=len(s)
#     n=len(t)
#     if m < n:
#         return -1
#     i=0
#     while i<=m-n:
#         j=0
#         while j<n:
#             if s[i+j]!=t[j]:
#                 break
#             j=j+1
#         if j==n:
#             return i
#         i=i+1
#     return -1
# s="ababcabcd12"
# print(main(s,"abc"),s.find("abc"))
# print(main(s,"ab"),s.find("ab"))
# int=['a','b','c']
# print(int)
# print(type(int))
# a=['p','shichao','1999','12048','dawd']
# b=[1,2,3,4,5,6,7,8]
# print('a[0]',a[0])
# print('b[1:5]',a[1:4])
#
# list = ['physics','chemistry',1997,2000]
#
# print("Value available at index 2:")
# print(list[2])
# print(list)
# list[2] = 2001
#
# print("New value available at index 2:")
# print(list[2])
# print(list)

# i=[12301854235,12,4,5,7567,85,646,363,5345,2]
# print(i)
# del i[4]
# print(i)

# list=['a','b','c']
# print('a' in list)
# print('A' in list)
# print('b' not in list)
# print('A' not in list)
# c=[123,'qwe','eqsdad','fes']
# c.append(12314)
# print(c)


# x=1234
# x=list(str(x))
# x.append('hi')
# print(x)

c=[1,2,3,4,'1qsc','qdscx',1,1,1,1]
# print(c.count(1))
x=[23,'qwwe',1098]
z=[1,4,3,2,3,4,5,6]
# c.extend(x)
# print(c)
# c.insert(8,x)
# print(c)
# c.remove(1)
# print(c)
# c.pop()
# print(c)
# c.pop(0)
# print(c)
# c.reverse()
# print(c)
# c.sort()
# print(c)

# def fun(a,x,*z):
#     print(a,x)
#     print(z,x)
# fun(1,23,888889)
#  fun(1,2,3,4,5)
# def mmax(*q):
#      print(q)
#      m=q[0]
#      for i in range (len(q)):
#          if m<q[i]:
#              m=q[i]
#      return m
# print(mmax(23,88))
# print(mmax(123,9))
# c={'Name':'xiaoming','nianling':'18'}
# print(c['Name'])
# print(c['nianling'])
# c={'Name':'Zara','Age':7,}
# print(c['a'])
# c={'名字':'xiaoming','年龄':18}
# print(len(c))
# print(c.keys())
# c.clear()
# print(c)
# print(c.get('ai'))
# def f():
#     d={}
#     d["名字"]="xiaomin"
#     d["年龄"]=20
#     d["性别"]="男"
#     return d
# def f2(d):
#     keys=d.keys()
#     for i in keys:
#         print(i,d[i])
# d=f()
# print(d)
# f2(d)