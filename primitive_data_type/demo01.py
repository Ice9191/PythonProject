# 变量定义
from enum import Flag
from idlelib.iomenu import encoding

x = 10           # 整数
y = 3.14         # 浮点数
name = "Alice"   # 字符串
is_active = True # 布尔值
# Python允许你同时为多个变量赋值
a = b = c = 1
# 也可以为多个变量同时指定不同的值
d, e, f = 1, 2, "runoob"
# 可以通过type()函数查看变量的类型
print(type(x))         # <class 'int'>
print(type(y))         # <class 'float'>
print(type(name))      # <class 'str'>
print(type(is_active)) # <class 'bool'>

# 还可以使用isinstance()判断变量类型
a = 1+9j
print(isinstance(a, complex))

print("-----------------------------------------")

'''
isinstance和type的区别在于：
    type()不会认为子类是一种父类类型
    isinstance()会认为子类是一种父类类型
'''
class A:
    pass

class B(A):
    pass


print(isinstance(A(), A))
print(type(A()) == A)
print(isinstance(B(), A)) # True
print(type(B()) == A)     # False

print("------------------------------------------")

# Python3中，bool是int的子类，True和False可以和数字相加，True==1、False==0会返回True，但可以通过is来判断对象身份
print(issubclass(bool, int))
print(True == 1)
print(False == 0)
print(True + 1)
print(False + 1)
# is比较的是对象身份(是否是同一个对象)
# print(1 is True) # False
# print(0 is False) # False

# 当你指定一个值时，Number对象就会被创建
var1 = 1
var2 = 10
# 可以使用del语句删除对象引用
del var1, var2

print("---------------------------------------------------")

# 数值运算
print(5 + 4)    # 加法
print(4.3 - 2)  # 减法
print(3 * 7)    # 乘法
print(2 / 4)    # 除法，得到一个浮点数
print(2 // 4)   # 整除，得到一个整数(向下取整)
print(17 % 3)   # 取余
print(2 ** 5)   # 乘方

print("---------------------------------------------------")

my_str = 'Runoob'       # 定义一个字符串变量(避免使用str作为变量名，会覆盖内置类型)
print(my_str)           # 打印整个字符串：Runoob
print(my_str[0:-1])     # 打印索引0到倒数第二个字符(不含最后一个)：Runoo
print(my_str[0])        # 打印第一个字符：R
print(my_str[2:5])      # 打印索引2、3、4的字符(不含索引5)：noo
print(my_str[2:])       # 打印从索引2开始到末尾：noob
print(my_str * 2)       # 重复打印两次：RunoobRunoob
print(my_str + "TEST")  # 字符串拼接：RunoobTEST

# Python使用反斜杠\转义特殊字符，如果你不想让反斜杠发生转义，可以在字符串前面添加一个r，表示原始字符串
print('Ru\noob')
print(r'Ru\noob')
# 与C字符串不同的是，Python字符串不能被改变。向一个索引位置赋值，比如word[0] = 'm'会报错
word = 'Python'
print(word[0], word[5])
print(word[-1], word[-6])

print("------------------------------------------------------")

# 布尔类型的值和类型
a = True
b = False
print(type(a))  # <class 'bool'>
print(type(b))  # <class 'bool'>

# 布尔类型的整数表现
print(int(True))    # 1
print(int(False))   # 0

# 使用bool()函数进行转换
print(bool(0))          # False
print(bool(42))         # True
print(bool(''))         # False
print(bool('Python'))   # True
print(bool([]))         # False
print(bool([1,2,3]))    # True

# 布尔逻辑运算
print(True and False)   # False
print(True or False)    # True
print(not True)         # False

# 布尔比较运算
print(5 > 3)    # True
print(2 == 2)   # True
print(7 < 4)    # False

# 布尔值在控制流中的应用
if True:
    print("This will always print")

if not False:
    print("This will also always print")

x = 10
if x:
    print("x是非零值，在布尔上下文中为True")

print("-------------------------------------------")

my_list = ['abcd', 786, 2.23, 'runoob', 70.2] # 避免使用list作为变量名，会覆盖内置类型
tinylist = [123, 'runoob']
print(my_list)              # 打印整个列表：['abcd', 786, 2.23, 'runoob', 70.2]
print(my_list[0])           # 打印第一个元素(索引0)：abcd
print(my_list[1:3])         # 打印索引1和2的元素(不含索引3)：[786, 2.23]
print(my_list[2:])          # 打印从索引2开始到末尾的所有元素：[2.23, 'runoob', 70.2]
print(tinylist * 2)         # 重复打印tinylist两次：[123, 'runoob', 123, 'runoob']
print(my_list + tinylist)   # 拼接两个列表

# 与Python字符串不一样的是，列表中的元素是可以改变的
a = [1,2,3,4,5,6]
a[0] = 9
a[2:5] = [13,14,15]
print(a)
a[2:5] = [] # 将对应的元素值设置为空列表，即删除这些元素
print(a)

# Python列表截取可以接收第三个参数，参数作用是截取的步长，以下实例在索引1到索引4的位置设置步长为2(每隔一个位置取一个元素)来截取列表
letters = ['r', 'u', 'n', 'o', 'o', 'b']
print(letters[1:4:2])

# 如果第三个参数为负数表示逆向读取，以下实例用于翻转字符串中的单词顺序
def reverseWords(input):
    # 通过空格将字符串分隔，把各个单词分隔为列表
    inputWords = input.split(" ")
    print(inputWords)

    # inputWords[-1::-1]三个参数说明：
    # 第一个参数-1表示从最后一个元素开始
    # 第二个参数为空，表示移动到列表开头，如果没有第三个参数，则表示移动到列表末尾
    # 第三个参数-1表示逆向步进(每次向左移动一个位置)
    inputWords = inputWords[-1::-1]
    print(inputWords)

    # 重新用空格拼接单词
    output = ' '.join(inputWords)
    return output

if __name__ == "__main__":
    input = 'I like runoob'
    rw = reverseWords(input)
    print(rw)

print("-----------------------------------------------")

# 元组（tuple）与列表类似，不同之处在于元组的元素不能修改。元组写在小括号 () 里，元素之间用逗号隔开。
my_tuple = ('abcd', 786, 2.23, 'runoob', 70.2) # 避免使用tuple作为变量名
tinytuple = (123, 'runoob')
print(my_tuple)             # 输出完整元组
print(my_tuple[0])          # 输出第一个元素：abcd
print(my_tuple[1:3])        # 输出索引1和2的元素：(786, 2.23)
print(my_tuple[2:])         # 输出从索引2开始的所有元素
print(tinytuple * 2)        # 输出两次tinytuple
print(my_tuple + tinytuple) # 连接两个元组

tup = (1,2,3,4,5,6)
print(tup[0])
print(tup[1:5])
# tup[0] = 11 # 修改元组元素的操作是非法的

tup1 = ()           # 空元组
tup2 = (20,)        # 一个元素，需要在元素后添加逗号
not_a_tuple = (42)  # 这是整数42，不是元组

print("----------------------------------------")

# Python中的集合(Set)中的元素不会重复，创建一个空集合必须用set()而不是{}，因为{}创建的是一个空字典
# 在 Python 中，集合使用大括号 {} 表示，元素之间用逗号 , 分隔。也可以使用 set() 函数创建集合。
sites = {'Google', 'Taobao', 'Runoob', 'Facebook', 'Zhihu', 'Baidu', 'Taobao'}
print(sites)    # 输出集合(无序，重复元素会被自动去掉)

# 成员测试
if 'Runoob' in sites:
    print('Runoob在集合中')
else:
    print('Runoob不在集合中')

# set可以进行集合运算
a = set('abracadabra')
b = set('alacazam')
print(a)        # a中的唯一字符
print(b)
print(a - b)    # a和b的差集(在a中但不在b中)
print(a | b)    # a和b的并集(在a或b中)
print(a & b)    # a和b的交集(同时在a和b中)
print(a ^ b)    # a和b的对称差集(在a或b中，但不同时存在)

print("---------------------------------------------------")

# 字典是一种映射类型，用 {} 标识，它是一个 键(key) : 值(value) 的集合。键(key) 必须使用不可变类型，且在同一个字典中键必须是唯一的。
my_dict = {}
my_dict['one'] = "1 - 菜鸟教程"
my_dict[2] = "2 - 菜鸟工具"
tinydict = {'name':'runoob', 'code':1, 'site':'www.runoob.com'}
print(my_dict)
print(my_dict['one'])       # 输出键为'one'的值
print(my_dict[2])           # 输出键为2的值
print(tinydict)             # 输出完整的字典
print(tinydict.keys())      # 输出所有键
print(tinydict.values())    # 输出所有值

# 构造函数dict()可以直接从键值对序列中构建字典
print(dict([('Runoob', 1), ('Google', 2), ('Taobao', 3)]))
print({x: x ** 2 for x in (2, 4, 6)})
print(dict(Runoob=1, Google=2, Taobao=3))

print("-------------------------------------------")

# 创建bytes对象最常见的方式是使用b前缀
x = b"hello"        # 使用b前缀创建bytes对象
print(x)            # b'hello'
print(type(x))      # <class 'bytes'>
print(x[0])         # 104('h'的ASCII值，bytes元素是整数)

# 也可以使用bytes()函数将其他类型的对象转换为bytes类型，第二个参数指定编码方式
x = bytes("hello", encoding="utf-8")

# 与字符串类型类似，bytes 类型也支持切片、拼接、查找、替换等操作。由于 bytes 类型是不可变的，修改操作需要创建一个新的 bytes 对象
x = b"hello"
y = x[1:3]          # 切片操作，得到b'el'
z = x + b"world"    # 拼接操作，得到b'helloworld'
print(y)            # b'el'
print(z)            # b'helloworld'

# 需要注意的是，bytes 类型中的元素是整数值，因此在进行比较操作时需要使用相应的整数值。可以用 ord() 函数将字符转换为对应的整数值
x = b"hello"
if x[0] == ord("h"):    # ord("h")返回104
    print("第一个元素是'h'")