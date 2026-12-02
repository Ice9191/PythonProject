# 元组
my_tuple = (1, 2, 3, 4, 5)
print(my_tuple)

my_tuple = (50)
print(type(my_tuple))   # <class 'int'>
my_tuple = (50,)
print(type(my_tuple))   # <class 'tuple'>

# 修改元组：元组中的元素值是不允许修改的，但我们可以对元组进行连接组合
tup1 = (12, 34.56)
tup2 = ('abc', 'xyz')
tup3 = tup1 + tup2
print (tup3)

# 删除元组：元组中的元素值是不允许删除的，但我们可以使用del语句来删除整个元组
tup = ('Google', 'Runoob', 1997, 2000)
print(tup)
del tup
print("删除后的元组 tup : ")
# print(tup)

print("---------------------------------")

# len(tuple)：计算元组元素个数
tuple1 = ('Google', 'Runooob', 'Taobao')
print(len(tuple1))  # 3

# max(tuple)：返回元组中元素最大值
tuple2 = ('5', '4', 'a')
print(max(tuple2))  # a

# min(tuple)：返回元组中元素最小值
print(min(tuple2))  # 4

# tuple(iterable)：将可迭代系列转换为元组
list = ['Google', 'Runooob', 'Taobao']
print(tuple(list))  # ('Google', 'Runooob', 'Taobao')
