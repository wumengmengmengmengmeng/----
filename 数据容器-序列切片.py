#得到新的序列
my_list = [1,2,3,4,5,6]
result = my_list[1:4]
print(f"{result}")
#对tuple进行切片
my_tuple = (0,1,2,3,4,5,6)
result2 = my_tuple[:]#起始位置和结束都不写，步长为1可以省略
print(f"{result2}")
#对字符串
my_str = "9123456"
result3 = my_str[::2]
print(f"{result3}")
result4 = my_str[::-1]#等同于将序列翻转
print(f"{result4}")
result5 = my_str[::-2]#倒叙 取步长为2
#题目
you_str = "万如薪月，员序程马黑来，nohtyp学"
#倒叙字符串，切片取出
result6 = you_str[::-1][9:14]
print(f"{result6}")