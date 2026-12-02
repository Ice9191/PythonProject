# Python数字数据类型用于存储数值，数据类型是不允许改变的，这就意味着如果改变数字数据类型的值，将重新分配内存空间
import math
from math import ceil, exp, fabs, floor, log, log10, sqrt
from random import choice, randrange, random, seed, shuffle, uniform

from primitive_data_type.demo01 import my_list

var1 = 1
var2 = 10
# 可以使用del语句删除一些数字对象的引用
del var1,var2

# 可以使用十六进制和八进制来代表整数
num1 = 0xa0f
print(num1)
num2 = 0o37
print(num2)

print("------------------------------------")

# 数学函数
# abs(x)：返回数字的绝对值
print(abs(-10)) # 10

# ceil(x)：返回数字的上入整数
print(ceil(4.1))    # 5

# exp(x)：返回e的x次幂
print(exp(1))   # 2.718281828459045

# fabs(x)：以浮点数形式返回数字的绝对值
print(fabs(-10))    # 10.0

# floor(x)：返回数字的下舍整数
print(floor(4.9))   # 4

# log(x)
print(log(math.e))  # 1.0
print(log(100, 10)) # 2.0

# log10(x)：返回以10为基数的x的对数
print(log10(100))   # 2.0

# max(x1,x2,x3,...)：返回给定参数的最大值，参数可以为序列
print(max(1,2,3,4)) # 4

# min(x1,x2,x3,...)：返回给定参数的最小值，参数可以为序列
print(min(1,2,3,4)) # 1

# modf(x)：返回x的整数部分与小数部分，两部分的数值符号与x相同，整数部分以浮点型表示
print(math.modf(2.5))   # (0.5, 2.0)

# pow(x,y)：x**y运算后的值
print(pow(2,3)) # 8

# round(x,[n])：返回浮点数x的四舍五入值，如给出n值，则代表舍入到小数点后的位数
print(round(1.512, 1))  # 1.5

# sqrt(x)：返回数字x的平方根
print(sqrt(4))  # 2.0

print("-------------------------------------------------")

# 随机数函数
# choice(seq)：从序列的元素中随机挑选一个元素
print(choice(range(10)))    # 从0-9中随机挑选一个整数

# randrange([start],stop,[step])：从指定范围内，按指定基数递增的集合中获取一个随机数，基数默认值为1
print(randrange(1,99,1))

# random()：随机生成下一个实数，它在[0,1)范围内
print(random())

# seed(x)：改变随机数生成器的种子seed
seed(100)

# shuffle(lst)：将序列的所有元素随机排序
my_list = [1,2,3,4,5]
shuffle(my_list)
print(my_list)

# uniform(x,y)：随机生成下一个实数，它在[x,y]范围内
print(uniform(90,99))

print("------------------------------------------")

# 三角函数
