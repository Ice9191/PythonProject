# 可更改(mutable)与不可更改(immutable)对象
# 在 python 中，strings, tuples, 和 numbers 是不可更改的对象，而 list,dict 等则是可以修改的对象。
# 不可变类型：变量赋值 a=5 后再赋值 a=10，这里实际是新生成一个 int 值对象 10，再让 a 指向它，而 5 被丢弃，不是改变 a 的值，相当于新生成了 a。
# 可变类型：变量赋值 la=[1,2,3,4] 后再赋值 la[2]=5 则是将 list la 的第三个元素值更改，本身la没有动，只是其内部的一部分值被修改了。
# python 函数的参数传递：
# 1. 不可变类型：类似 C++ 的值传递，如整数、字符串、元组。如 fun(a)，传递的只是 a 的值，没有影响 a 对象本身。如果在 fun(a) 内部修改 a 的值，则是新生成一个 a 的对象。
# 2. 可变类型：类似 C++ 的引用传递，如 列表，字典。如 fun(la)，则是将 la 真正的传过去，修改后 fun 外部的 la 也会受影响
from primitive_data_type.demo01 import my_list


# python 传不可变对象实例
# 通过 id() 函数来查看内存地址变化
def change(a):
    print(id(a))    # 指向的是同一个对象 140706604184696
    a = 10
    print(id(a))    # 一个新对象 140706604184984

a = 1
print(id(a))    # 140706604184696
change(a)

# 传可变对象实例
# 可变对象在函数里修改了参数，那么在调用这个函数的函数里，原始的参数也被改变了。
def changeme(mylist):
    mylist.append([1,2,3,4])
    print("函数内取值：", mylist)
    return

mylist = [10,20,30]
changeme(mylist)
print("函数外取值：", mylist)

print("--------------------------------------")

# 以下是调用函数时可使用的正式参数类型：
# 1. 必需参数
# 2. 关键字参数
# 3. 默认参数
# 4. 不定长参数

# 不定长参数
# 你可能需要一个函数能处理比当初声明时更多的参数。这些参数叫做不定长参数，和上述 2 种参数不同，声明时不会命名。
# def functionname([formal_args,] *var_args_tuple ):
#    "函数_文档字符串"
#    function_suite
#    return [expression]
# 加了星号 * 的参数会以元组(tuple)的形式导入，存放所有未命名的变量参数。

def printinfo(arg1, *vartuple):
    print("输出：")
    print(arg1) # 70
    print(vartuple) # (60, 50, 'nihao')
    return

printinfo(70, 60, 50, 'nihao')

# 还有一种就是参数带两个星号 **基本语法如下：
# def functionname([formal_args,] **var_args_dict ):
#    "函数_文档字符串"
#    function_suite
#    return [expression]
# 加了两个星号 ** 的参数会以字典的形式导入

def printinfo(arg1, **vardict):
    print("输出：")
    print(arg1) # 1
    print(vardict)  # {'a': 2, 'b': 3, 'c': 4}

printinfo(1, a=2, b=3, c=4)

# 声明函数时，参数中星号 * 可以单独出现，如果单独出现星号 *，则星号 * 后的参数必须用关键字传入
# 总共只有 a、b、c 三个参数
def f(a,b,*,c):
    return a+b+c

print(f(1, 2, c=3))

print("-----------------------------------------------------------")

# Python 使用 lambda 来创建匿名函数。
# 所谓匿名，意即不再使用 def 语句这样标准的形式定义一个函数。
# lambda 只是一个表达式，函数体比 def 简单很多。
# lambda 的主体是一个表达式，而不是一个代码块。仅仅能在 lambda 表达式中封装有限的逻辑进去。
# lambda 函数拥有自己的命名空间，且不能访问自己参数列表之外或全局命名空间里的参数。
# 虽然 lambda 函数看起来只能写一行，却不等同于 C 或 C++ 的内联函数，内联函数的目的是调用小函数时不占用栈内存从而减少函数调用的开销，提高代码的执行速度。
# lambda 函数的语法只包含一个语句，如下：
# lambda [arg1 [,arg2,.....argn]]:expression

# 设置参数 a 加上 10
# 这个x就是一个匿名函数
x = lambda a : a+10
print(x(5)) # 15

# 以下实例匿名函数设置两个参数
sum = lambda arg1, arg2 : arg1 + arg2
print ("相加后的值为 : ", sum( 10, 20 ))  # 30
print ("相加后的值为 : ", sum( 20, 20 ))  # 40

# 我们可以将匿名函数封装在一个函数内，这样可以使用同样的代码来创建多个匿名函数。
# 以下实例将匿名函数封装在 myfunc 函数中，通过传入不同的参数来创建不同的匿名函数：
def myfunc(n):
    return lambda a : a * n

mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))    # 22
print(mytripler(11))    # 33

# 如果函数没有使用 return 语句，则函数返回的是None对象