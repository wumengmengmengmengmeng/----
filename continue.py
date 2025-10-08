'''
for i in range(1,5):
    print("yuyuyu")
    continue#直接结束
    print("youyouyou")

for x in range(1,5):
    print("first")
    for y in range(1,4):
        print("second")
        continue#中断所在循环的当次执行，直接进入下一次
        print("third")
    print("four")


for x in range(1,101):
    print("yuju1")
    break
    print("yuju2")
print("3")
'''
for i in range(1,7):
    print("yuyuyu")
    for x in range(1,3):
        print("222")
        break#内层循环直接结束 直接结束所在循环
        print("yuyuyu")
    print("youyouyoy")