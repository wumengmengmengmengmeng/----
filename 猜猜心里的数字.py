num = 888
if int(input("请猜一个数字："))==num:
    print ("恭喜您第一次就猜对了")
elif int(input("猜错了。请再猜一个数字：")) == num:
    print("恭喜您猜对了")
elif int(input("又猜错了，请最后再次一次：")) == num :
    print("恭喜你，最后一次猜对了")
else :
    print("滚出去")
