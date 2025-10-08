'''
height = int(input("请输入您的身高（cm）:"))
vip_level = int(input("请输入您的VIP级别（1-5）："))
day = int(input("请输出今天的日子："))
if height<120:
    print("您的身高小于120，请免费游玩")
elif vip_level >3:
    print("您的VIP级别大于3，可以免费游玩")
elif day == 1:
    print("youwan ")

else :
    print("滚出去")

'''
# #只能执行一个条件
if int(input("请输入您发的身高（cm ）:"))<120:
    print("yoyouyoyu")
elif int(input("请输入您的VIP等级：")) >3:
    print("sssvip")
elif int(input("qinggaosuwo jintianjihao :")) == 1:
    print("free")
else :
    print("滚出去")

