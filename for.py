'''
name = "itheima"
for x in name :#遍历循环
    #将name 的内容，挨个取出赋予x临时变量
    #就可以在循环体内对x进行处理
    print(x)
'''
name = "itheima is brand of itcast"
count = 0
for x in name:
    if x =='a':
        count+=1
print(f"count={count}")