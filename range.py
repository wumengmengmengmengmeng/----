'''
for x in range(80,100,10):
    print(x)
    #不包含最后一个本身的序列  不包括100
    for x in range(10):
        print(f"送玫瑰花{x}")

i=0
for i in range(1,101):
    print(f"{i}")
    for j in range(1,11):
        print(f"{j}")
    print("iloveyou")
print(f"di {i} tian")
'''
for x in range(1,10):
    for j in range(1,x+1):
        print(f"{j}*{x}={j*x}\t",end='')
    print()