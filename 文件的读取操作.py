#打开文件
#f = open("D:\测试.txt","r",encoding="UTF-8")
#print(type(f))

#读取文件-read()

#print(f"{f.read(10)}")
#print(f"读取全部内容{f.read()}")

print("-----------------------------")

#读取文件 - readlines()

#lines = f.readlines()
#print(f"lines对象的类型：{type(lines)}")
#print(f"lines对象的内容是：{lines}")

#读取文件readline() 一次读取一行
'''
line1 = f.readline()
line2 = f.readline()
line3 = f.readline()
print(f"第一行的数据是：{line1}")
print(f"第二行的数据是：{line2}")
print(f"第三行的数据是：{line3}")

#for 循环读取文件 行

for line in f:
    print(f"每一行的数据时：{line}")

#文件的关闭 结束文件的暂用
f.close()#文件的关闭
time.sleep(500000)#暂停500000秒

#with open 语法操作文件


with open("D:\测试.txt","r",encoding="UTF-8") as f:
    for line in f :
        print(f"每一行的数据是：{line}")
time.sleep(500000)
'''
#打开文件,以读取模式打开
#itheima 出现的次数


f = open ("D:\word.txt","r",encoding = "UTF-8")
'''
content = f.read()
count = content.count("itheima ")
print (f"{count}次")

'''

#方式2：读取内容，一行一行读取
count = 0 #使用count 变量来累计itheima 出现的次数
for line in f:
    line = line.strip()   #去除开头和结尾的空格以及换行符
    words = line.split(" ")
    for word in words:
        if word == "itheima":
            count +=1 #如果单词是itheima,进行数量的累加加一
print(f"itheima出现的次数 {count}")
#关闭文件
f.close()