import time
#f = open ("D:/tet.tet","w",encoding = "UTF-8")
#write 写入
#f.write ("hello world!!")#写入到内存中
#f.flush()#将内存中积攒的内容，写入到硬盘的文件中
#f.close()
#f = open ("D:/tet.tet","a",encoding = "UTF-8")
#f.write("\n黑马程员")#换行写出
#f.close()
#“ a ”文件追加 不会清除之前的
#" w " 文件写入 没有原有内容会创建 加入新的会清除以前的

# 综合使用

fr = open ("D:/bill.txt","r",encoding = "UTF-8")
#打开文件得到文件对象 准备写入
fw = open("D:/bill.txt.bak","w",encoding = "UTF-8")
for line in fr:
    line = line.strip()#开头结尾的 空格回车换行符 等清除掉
    if line.split(",")[4] == "正式":
        continue#进入下一次循环
        #将内容写出去
    fw.write(line)
        #由于前面对内容进行了strip()操作，手动写换行符
    fw.write("\n")
fr.close()
fw.close()

'''
fr = open("D:/bill.txt", "r", encoding="UTF-8")
fw = open("D:/bill.txt.bak", "w", encoding="UTF-8")

for line in fr:
    line = line.strip()

    # 跳过空行
    if not line:
        continue

    # 分割行并检查字段数量
    parts = line.split(",")
    if len(parts) < 5:  # 确保至少有5个字段
        print(f"跳过格式错误的行: {line}")
        continue

    # 检查第5个字段（索引4）是否为"正式"
    if parts[4] == "正式":
        continue  # 跳过正式行

    # 写入非正式行（注意缩进修正）
    fw.write(line)
    fw.write("\n")

fr.close()
fw.close()'''