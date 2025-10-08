'''
def say_hi():
    print("hihioohioh")

say_hi()
def add(x,y,z):
    result = x*y*z
    print(f"{x}*{y}*{z}={x*y*z}")

add(3,2,101)
'''
def temp(x):
    if x <=37.3:
        print(f"huanyinlaidaoheimachengxuyuan!qingchushinidejiankangma,temp={x} ")
    else:
        print(f"temp{x}")
temp(32.2)
def add(z,j):
    '''
    :param z:
    :param j:
    :return:
    '''


    result = z+j
    return result
a = add(3,1)
print(a)
def none():
    print("888")
result = none()
print(f"{result}")
print(f"{type(result)}")
def check_age(x):
    if x>=18:
        return "success"
    else :
        return None
result = check_age(16)
if not result:#“如果 result 没有返回有效结果（None/空/False），就执行某些处理
    #进入if 表示result为none 即为flase

    print("gun")
#嵌套调用
def function_a ():
    print("---1---")
def function_b ():
    print("---2---")
    function_a()
    print("---3---")
function_b()
num = 500
def texta():
    print(f"{num}")
def textb():
    global num # global关键字 声明为全局变量
    num = 666
    print(f"{num}")
texta()
textb()
print(f"{num}")