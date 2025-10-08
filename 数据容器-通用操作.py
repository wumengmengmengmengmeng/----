my_list = [4,5,6,1,2,0]
my_tuple = (9,3,4,2,1,5,6)
my_str = "abcdefg"
my_set = {9,3,4,2,1,5,6}
my_dict = {"key1":1,"key2":2,"key3":3,"key4":4}
print(f"{max(my_list)}")
print(f"{max(my_tuple)}")
#容器转列表 其他不能转换成字典 字典可以转成其他的
print(f"{list(my_list)}")
print(f"{list(my_tuple)}")
print(f"{list(my_str)}")
#转元组
print(f"{tuple(my_list)}")
print(f"{tuple(my_tuple)}")
#进行容器的排序
print(f"{sorted(my_list)}")
print(f"{sorted(my_tuple)}")
print(f"{sorted(my_str)}")
#反向排列结果
print(f"{sorted(my_list,reverse=True)}")
print(f"{sorted(my_tuple,reverse=True)}")
print(f"{sorted(my_str,reverse=True)}")
#字符串比较大小
print(f"abd大于adc,结果{ 'abd' > 'abc' }")