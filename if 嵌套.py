'''
print("欢迎来到黑马动物园")
if int(input("请输入您的身高（cm）:")) >= 120:
    print ("you need to pay")
    print("if your vip >3 ,you are free to play")
    if int(input("请输入您的vip等级："))>=3:
        print ("you can be free to visit")
    else :
        print ("give me money")

else :
    print("free")
'''
'''
age = int(input("请输入您的年龄："))
if age>=18 and age <=30:
    print("恭喜你，满足领取的第一个条件")
    if int(input("请输入您的入职时间"))>=2:
        print("恭喜您，可以领取")
    elif int(input("请输入您的级别："))>=3:
        print("恭喜您，成功领取")
    else:
        print("gunchuqu")
else:
    print("很遗憾，您不满足条件")
'''
age  = 24
year = 1
level = 2
if age >=18:
    print("恭喜您，您成年了")
    if age <=30:
        print("恭喜您，您年纪达标了")
        if year >=2:
            print("成功领取")
        elif level >=3:
            print("成功领取")
        else:
            print("对不起，您的条件不符合，欢迎您下次再来")
    else:
        print("不害意思，您年纪太大了")

else:
    print("不好意思，小朋友不能领取")
