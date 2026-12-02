# 迭代器
# 迭代是 Python 最强大的功能之一，是访问集合元素的一种方式。
# 迭代器是一个可以记住遍历的位置的对象。
# 迭代器对象从集合的第一个元素开始访问，直到所有的元素被访问完结束。迭代器只能往前不会后退。
# 迭代器有两个基本的方法：iter() 和 next()。
from time import sleep

# 字符串，列表或元组对象都可用于创建迭代器
list = [1,2,3,4]
it = iter(list) # 创建迭代器对象
print(next(it)) # 输出迭代器的下一个元素1
print(next(it)) # 输出迭代器的下一个元素2

# 迭代器对象可以使用常规for语句进行遍历
list = [1,2,3,4]
iterator = iter(list)
for x in iterator:
    print(x, end=" ")   # 1 2 3 4
print()

# 也可以使用 next() 函数
# import sys
# list = [1,2,3,4]
# it = iter(list)
# while True:
#     try:
#         print(next(it))
#     except StopIteration:
#         sys.exit()

# 创建一个迭代器
# 把一个类作为一个迭代器使用需要在类中实现两个方法 __iter__() 与 __next__() 。
# 如果你已经了解的面向对象编程，就知道类都有一个构造函数，Python 的构造函数为 __init__(), 它会在对象初始化的时候执行。
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self
    def __next__(self):
        x = self.a
        self.a += 1
        return x

myclass = MyNumbers()
myiter = iter(myclass)
print(next(myiter))
print(next(myiter))

# StopIteration
# StopIteration 异常用于标识迭代的完成，防止出现无限循环的情况，在 __next__() 方法中我们可以设置在完成指定循环次数后触发 StopIteration 异常来结束迭代。
# 在 20 次迭代后停止执行
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        if self.a <= 20:
            x = self.a
            self.a += 1
            return x
        else:
            raise StopIteration

myclass = MyNumbers()
myiter = iter(myclass)
for x in myiter:
    print(x)

print("--------------------------------------------")

# 生成器
# 在 Python 中，使用了 yield 的函数被称为生成器（generator）。
# yield 是一个关键字，用于定义生成器函数，生成器函数是一种特殊的函数，可以在迭代过程中逐步产生值，而不是一次性返回所有结果。
# 跟普通函数不同的是，生成器是一个返回迭代器的函数，只能用于迭代操作，更简单点理解生成器就是一个迭代器。
# 当在生成器函数中使用 yield 语句时，函数的执行将会暂停，并将 yield 后面的表达式作为当前迭代的值返回。
# 然后，每次调用生成器的 next() 方法或使用 for 循环进行迭代时，函数会从上次暂停的地方继续执行，直到再次遇到 yield 语句。这样，生成器函数可以逐步产生值，而不需要一次性计算并返回所有结果。
# 调用一个生成器函数，返回的是一个迭代器对象。
# 下面是一个简单的示例，展示了生成器函数的使用：
def countdown(n):
    while n>0:
        yield n
        n -= 1
        print(f"n减1为：{n}")

# 创建生成器对象(这一步不会执行countdown函数中的代码)
generator = countdown(5)
# 通过迭代生成器获取值
print(next(generator))
print(next(generator))
print(next(generator))
print("----------------")
# 使用for循环迭代生成器
for val in generator:
    print(val)