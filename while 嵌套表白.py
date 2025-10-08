i=1
#空格的缩进决定层次关系

while i<=100:
    print(f"今天是第{i},准备。。。")
    j=1
    while j <=10 :
        print (f"送花给小媚第{j}只玫瑰花")
        j+=1

    print(" i favor you ")
    i+=1
print (f"jianchi dao di i tian {i-1}")
#print语句不换行  end="
print("hello",end='')
print ("iii")
#字表符 \t 对齐
print("hello\twold")
print("hihihi\twans")

i = 1
while i<=9:
    j=1
    while j<=i:
        print (f"{j}*{i}={j*i}\t",end='')
        j+=1
    i+=1
    print()