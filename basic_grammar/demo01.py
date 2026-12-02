# 合法标识符
from operator import itemgetter
from turtledemo.sorting_animate import start_ssort
from unittest import suite

age = 25
user_name = "Alice"
_total = 100
MAX_SIZE = 1024
# calculate_area() 函数名，动词+名词
# StudentInfo 类名，首字母大写（驼峰命名法）
# __private_var 双下划线开头，有特殊含义

# 非法标识符
# 2nd_place = "silver" 错误：以数字开头
# user-name = "Bob" 错误：包含连字符
# class = "Math" 错误：使用关键字
# $price = 9.99 错误：包含特殊字符
# for = "loop" 错误：使用关键字

# Python3允许使用Unicode字符作为标识符，可以用中文作为变量名，非ASCII标识符也是允许的了
姓名 = "张三" # 合法
π = 3.14159 # 合法

# 测试标识符是否合法
def is_valid_identifier(name):
    try:
        exec(f"{name} = None")
        return True
    except:
        return False

print(is_valid_identifier("2var")) # False
print(is_valid_identifier("var2")) # True

import keyword
print(keyword.kwlist)

print("-------------------------------------------------------")

# Python中单行注释以#开头
# 第一个注释
print("hello, Python!") # 第二个注释

# 多行注释可以用多个#号，还有'''和"""
# 第一个注释
# 第二个注释

'''
第三个注释
第四个注释
'''

"""
第五个注释
第六个注释
"""

print("hello, Python!!!")

if True:
    print("True")
else:
    print("False")

if True:
    print("Answer")
    print("True")
else:
    print("Answer")
#  print("False") 缩进不一致，会导致直接报错

print("-----------------------------------------")

# Python通常是一行写完一条语句，但如果语句很长，我们可以使用反斜杠\来实现多行语句
item_one = 1
item_two = 2
item_three = 3
total = item_one + \
        item_two + \
        item_three
print(total)

# 在[],{}或()中的多行语句，不需要使用反斜杠\
total = ['item_one', 'item_two', 'item_three',
         'item_four', 'item_five']
print(total)

print("------------------------------------------")

word = '字符串'
sentence = "这是一个句子。"
paragraph = """这是一个段落，
可以由多行组成"""

str='123456789'

print(str)          # 输出字符串
print(str[0:1])     # 输出第一个到倒数第二个的所有字符
print(str[0])       # 输出字符串第一个字符
print(str[2:5])     # 输出从第三个开始到第六个的字符（不包含第六个）
print(str[2:])      # 输出从第三个开始后的所有字符
print(str[1:5])
print(str[1:5:2])   # 输出从第二个开始到第五个且每隔一个的字符（步长为2）
print(str * 2)      # 输出字符串两次
print(str + '你好')  # 连接字符串

print("---------------------------------------")

print('hello\nrunoob')  # 使用反斜杠(\)+n转义特殊字符
print(r'hello\nrunoob') # 在字符串前面添加一个r，表示原始字符串，不会发生转义

# input("\n\n按下enter键后退出。") # \n\n在结果输出前会输出两个新的空行，一旦用户按下enter键时，程序将退出

print("-------------------------------------------------")

# Python可以在同一行中使用多条语句，语句之间使用分号；分割
import sys; x = 'admin'; sys.stdout.write(x + '\n')

'''
缩进相同的一组语句构成一个代码块，我们称之代码组。
像if、while、def和class这样的复合语句，首行以关键字开始，以冒号(:)结束，该行之后的一行或多行代码构成代码组。
我们将首行及后面的代码组称为一个子句(clause)。
'''
"""if expression:
    suite
elif expression:
    suite
else:
    suite"""

# print默认输出是换行的，如果要实现不换行需要在变量末尾加上end=""
x="a"
y="b"
# 换行输出
print(x)
print(y)
print("------------")
#不换行输出
print(x, end="")
print(y, end="")
print()

print("---------------------------------------------------------")

import sys
print('命令行参数为：')
for i in sys.argv:
    print(i)
print('\n python路径为', sys.path)

from sys import argv, path # 导入特定的成员
print('path:', path) # 因为已经导入path成员，所以此处引用时不需要加sys.path

print(2 ** 3) # 表示2的3次方，即2*2*2=8

print("------------------------------------------------------------")