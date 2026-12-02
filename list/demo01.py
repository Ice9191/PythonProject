# 列表
from operator import eq

list = ['a','b',1,2,4]
print(list[0])  # a
print(list[-1]) # 4
print(list[0:1]) # ['a']
print(list[2:-1]) # [1,2]

# 更新列表append()方法
print ("第三个元素为 : ", list[2])
list[2] = 2001
print ("更新后的第三个元素为 : ", list[2], list)

list1 = ['Google', 'Runoob', 'Taobao']
list1.append('Baidu')
print ("更新后的列表 : ", list1)

# 删除列表del
print ("原始列表 : ", list)
del list[2]
print ("删除第三个元素 : ", list)

print("-----------------------------------")

# 导入operator模块
import operator
a = [1,2]
b = [2,3]
c = [2,3]
print(eq(a,b))  # False
print(eq(c,b))  # True

print("--------------------------------------")

# len(list)：列表元素个数
list = [1, 2, 3, 4, 5]
print(len(list))    # 5

# max(list)：返回列表元素最大值
print(max(list))    # 5

# min(list)：返回列表元素最小值
print(min(list))    # 1

# list(seq)：将元组转换为列表
tuple = (1, 2, 3, 4, 5)
# builtins 是 Python 内置模块，里面保存了所有内置函数和类型，builtins.list 就是原来的 list。
import builtins
print (builtins.list(tuple))    # [1, 2, 3, 4, 5]

# list.append(obj)：在列表末尾添加新的对象
list = [1, 2, 3, 4, 5]
list.append(6)
print (list)    # [1, 2, 3, 4, 5, 6]

# list.count(obj)：统计某个元素在列表中出现的次数
list = [1,'a','a',3,4,5]
print(list.count('a'))  # 2

# list.extend(seq)：在列表末尾一次性追加另一个序列中的多个值(用新列表扩展原来的列表)
list = [1, 2, 3]
list.extend([4, 5])
print (list)    # [1, 2, 3, 4, 5]

# list.index(obj)：从列表中找出某个值第一个匹配项的索引位置
list = [1, 2, 'a', 4, 5]
print(list.index('a'))  # 2

# list.pop([index=-1])：移除列表中的一个元素(默认最后一个元素)，并且返回该元素的值
list = [1, 2, 3, 4, 5]
print(list.pop())  # 5

# list.remove(obj)：移除列表中某个值的第一个匹配项
list = [1, 2, 3, 4, 3]
list.remove(3)
print (list)    # [1, 2, 4, 3]

# list.reverse()：反转列表中元素
list = [1, 2, 3, 4, 5]
list.reverse()
print (list)    # [5, 4, 3, 2, 1]

# list.sort(key=None,reverse=False)：对原列表进行排序
list = [26, 2, 3, 23, 12]
list.sort()
print (list)    # [2, 3, 12, 23, 26]

# list.clear()：清空列表
list = [1, 2, 3, 4, 5]
list.clear()
print (list)    # []

# list.copy()：复制列表
list = [1, 2, 3, 4, 5]
list2 = list.copy()
print (list2)    # [1, 2, 3, 4, 5]