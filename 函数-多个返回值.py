def test_return():
    return 1,2
x,y = test_return()
print(x)
print(y)
def user_info(name,age,gender):
    print(f"{name},{age},{gender}")
#位置传参 顺序不可调换
user_info('小明',20,'男')
#关键字传参  顺序可以调换
user_info(age = 11,name = '小王',gender = '女')
#缺省参数
def user_info(name,age,gender='男'):
    print(f"{name},{age},{gender}")
user_info('xiaowang' ,12)
user_info ('xiaojun',7,'nv')
#关键字传递

#不定长定义的形式参数 会作为元组存在，接收不定长数量的参数传入 *号
def user_info(*args):
    print(f"args参数的类型是：{type(args)},内容是：{args}")
user_info(1,2,3,'小明','男孩')

#关键字不定长,数量随意， **号
def user_info(**kwargs):
    print(f"args参数的类型是：{type(kwargs)},内容是：{kwargs}")
user_info(name = '小王',age = 11,gender = '男孩',addr = '北京')
#函数作为参数传递
def test_func(computer):
    result = computer (1,2)
    print(type(computer))
    print(result)
def computer(x,y):
    return x*y
test_func(computer)
def test_func(computer):
    result = computer(1,2)
    print(f"结果是：{result}")
#通过lambda匿名函数的形式，将匿名函数作为参数传入
test_func(lambda x,y:x+y)#更简单 但只能只用一次

