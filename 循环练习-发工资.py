'''
import random
jixiao = random.randint(1,10)
yue = 10000
gongzi = 1000
if yue >0:
    for i in range(1,21):
        if jixiao >=5:
            yue-=1000
            print(f"员工{i},发放工资{gongzi}元，账户剩余{yue}元。")
        elif jixiao < 5:
            print(f"员工{i}，绩效分{jixiao},低于5，不发工资，下一位。")
            continue
if yue==0:
            print("工资发完了，下个月再领取吧")

money = 10000
for i in range(1,21):
    import random#每个员工都会获得一个独立的随机绩效分数（1到10之间），这是正确的行为，因为每个员工的绩效应该单独评估。
    #放在外部 所有员工都会使用同一个随机绩效分数。例如，如果生成的分数是4，所有员工都不会发放工资；如果分数是10，所有员工都会尝试发放工资。
    # 这显然不符合需求，因为每个员工的绩效应该是独立的。
    socre = random.randint(1, 11)
    if socre < 5:
        print(f"员工{i}绩效分{socre},不满足，不发工资下一位")#如果大于5就执行后面的
        continue
    if money >=1000:
        money -=1000
        print(f"员工{i},发放工资1000元，账户剩余{money}元。")
    else :
        print("工资发完了，下个月再领取吧")
        break

'''
import random
money = 10000
for i in range(1,21):
    socre = random.randint(1,11)
    if socre < 5:
        print(f"员工{i}绩效分{socre},不满足，不发工资下一位")
        continue#跳过这个员工，进入下一次循环 下一个员工
    if money >=1000:
        money -=1000
        print(f"员工{i},发放工资1000元，账户剩余{money}元。")
    else:
        print("工资发完")
        break#没钱了 不进行下次的循环