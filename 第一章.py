import math

print("hello,wrold")
'''import math
s = input("输入一个数")
s = float(s)
if s >= 0:
    s = math.sqrt(s)
    print("平方根是：",s)
else:
    print("负数不能开平方")'''


m=12
print("|%d|" % m)
print("|%4d|" % m)
print("|%-4d|" % m)
print("|%04d|" % m)
print("|%-04d|" % m)
m=12345
print("|%d|" % m)
print("|%4d|" % m)
print("|%-4d|" % m)
print("|%04d|" % m)
print("|%-04d|" % m)

m=1.2345
print("|%f|" % m)
print("|%4f|" % m)
print("|%-4f|" % m)
print("|%04f|" % m)
print("|%-04f|" % m)

year=2015
month=1212
day=31
hour=23
minute=59
second=0
print("Time: % 04d-%02d-%02d %02d:%02d:%02d" % (year,month,day,hour,minute,second))

'''学生成绩
math=input("数学成绩:")
chinese=input("语文成绩:")
english=input("英语:")
math=float(math)
english=float(english)
chinese=float(chinese)
sum=math+english+chinese
print("总分：",sum,"平均:",sum/3)



m=input("矩阵的长")
s=input("矩阵的宽")
m=float(m)
s=float(s)
print("矩阵的面积",s*m)
print()'''


s=input("输入当前距离午夜的秒值")
s=int(s)
hh=s//3600;
remain=s%3600;
mm=remain//60;
ss=remain%60;
print("Time:%02d:%02d:%02d" % (hh,mm,ss))