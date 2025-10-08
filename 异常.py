try:
    f= open("D:/abc.txt","r",encoding = "UTF-8")
except:
    print("出现异常了，因为文件不存在，我将open的模式，改为w模式去打开")
    f = open("D:/abc.txt","w",encoding = "UTF-8")

def func1():
    print("这是func1开始执行")
    num = 1/0 #肯定有异常，除以 0 的异常
    print("fun1 结束执行")
def func2():
    print("func2 开始执行")
    func1()
    print("func2 结束执行")
#定义一个方法，调用上面的方法
def main():
    #捕获指定的异常
    try:
        func2()
    except Exception as e:#try 下面的语句或者函数有错误 except Exception as e 下面的语句才会执行
        #e为异常的对象 异常的具体信息
        print(f"出现异常了，异常的信息是：{e}")
main()

