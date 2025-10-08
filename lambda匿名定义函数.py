def test_func(computer):
    result = computer(1,2)
    print(f"结果是：{result}")
#通过lambda匿名函数的形式，将匿名函数作为参数传入
test_func(lambda x,y:x+y)#更简单 但只能只用一次

test_func(lambda x,y:x+y)#更简单 但只能只用一次
