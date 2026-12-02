# 隐式类型转换
# 对两种不同类型的数据进行运算，较低数据类型（整数）就会转换为较高数据类型（浮点数）以避免数据丢失
num_int = 123
num_flo = 1.23
num_new = num_int + num_flo
print("num_int数据类型为：", type(num_int))
print("num_flo数据类型为：", type(num_flo))
print("num_new值为：", num_new)
print("num_new数据类型为：", type(num_new))   # <class 'float'>

num_int = 123
num_str = "456"
print("num_int数据类型为：", type(num_int))
print("num_str数据类型为：", type(num_str))
# print(num_int + num_str)    # 整型和字符串类型运算结果会报错，输出 TypeError。 Python 在这种情况下无法使用隐式转换

print("-----------------------------------------------------")

# 显式类型转换
# int() 强制转换为整型
x = int(1)      # x输出结果为1
y = int(2.8)    # y输出结果为2
z = int("3")    # z输出结果为3
print(x,y,z)

# float() 强制转换为浮点型
x = float(1)        # x输出结果为1.0
y = float(2.8)      # y输出结果为2.8
z = float("3")      # z输出结果为3.0
w = float("4.2")    # w输出结果为4.2
print(x,y,z,w)

# str() 强制转换为字符串类型
x = str("s1")       # x输出结果为's1'
y = str(2)          # y输出结果为'2'
z = str(3.0)        # z输出结果为'3.0'
print(x,y,z,type(x),type(y),type(z))

# 整型和字符串类型进行运算，就可以用强制类型转换来完成
num_int = 123
num_str = "456"
print("num_int数据类型为：", type(num_int))
print("类型转换前，num_str数据类型为：", type(num_str))
num_str = int(num_str)  # 强制转换为整型
print("类型转换后，num_str数据类型为：", type(num_str))
num_sum = num_int + num_str
print("num_int与num_str相加结果为：", num_sum)
print("sum数据类型为：", type(num_sum))