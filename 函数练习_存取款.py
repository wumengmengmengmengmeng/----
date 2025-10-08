'''
题目的理解 打印多少东西 什么需要打印什么不需要
用False 和 True来判断 进不进入某些条件
contiue  来结束本次循环
break 结束全部
hand myself
money = 5000000
name = input("")
def check_money():
    print(f"{name}nihao,nindeyueshengyu{money}")
    return money
def add_money(x):
    global money
    money +=x
    check_money()
    print(f"{name}ninhao,{x}成功")
    print(f"{name},余额剩余{money}")

def minus_money(y):
    global money
    money -=y
    check_money()
    print(f"{name}ninhao,{y}成功")
    print(f"{name},余额剩余{money}")

def main():
    print(f"{name},您好，欢迎来到黑马银行ATM。请选择操作")
    print("查询余额\t【输入1】")
    print("存款\t\t【输入2】")
    print("取款\t\t[输入3]")
    print("推出\t\t[输入4]")
    print("请输入您的选择：")

main()
mode = int(input())
if mode == 1:
    check_money()

elif mode == 2:
    add_money(4000)

elif mode == 3:
    minus_money(3000)
'''
money = 5000000
name = input("请输入您的姓名：")
def check_money(keyword):
    if keyword:
        print("----------查询余额----------")

    print(f"{name},您好，您的余额剩余：{money}")

def save_money(x):
    global money
    money +=x
    print("----------存款----------")
    print(f"{name}您好，{x}")
    check_money(False)
def minus_money(y):
    global money
    money -=y
    print("----------取款----------")
    print(f"{name}您好，{y}")
    check_money(False)
def main():
    print("----------取款----------")
    print(f"{name},您好，欢迎来到黑马银行ATM。请选择操作")
    print("查询余额\t【输入1】")
    print("存款\t\t【输入2】")
    print("取款\t\t[输入3]")
    print("推出\t\t[输入4]")
    return input("请输入您的选择：")
#设置无限循环
while True:
    keyboard_input = main()
    if keyboard_input == "1":
        check_money(True)
        continue
    elif keyboard_input == "2":
        num = int(input("你想存多少钱，请输入："))
        save_money(num)
        continue
    elif keyboard_input == "3":
        num = int(input("你想取多少钱，请输入："))
        minus_money(num)
        continue
    else:
        print("完成")
        break