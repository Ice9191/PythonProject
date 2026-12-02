# 集合的特点：
# 1. 元素不重复：相同的元素只会保留一份。
# 2. 无序：元素没有固定的排列顺序，不支持通过索引访问。
# 3. 元素必须可哈希：可以包含整数、字符串、元组等符合条件的对象，但不能直接包含列表、字典等不可哈希对象。
# 4. 支持集合运算：可以进行并集、交集、差集、对称差集等操作。
# 5. 可以修改：普通 set 支持添加和删除元素。
# 集合常用于数据去重、成员判断以及多个数据集合之间的比较。

# 创建集合
# 使用大括号创建集合
s1 = {1, 2, 3, 4, 5}
print(s1)   # {1, 2, 3, 4, 5}
print(type(s1)) # <class 'set'>
# 使用 set() 从列表创建集合
s2 = set([4, 5, 6])
print(s2)   # {4, 5, 6}
# 从字符串创建集合
s3 = set("hello")
print(s3)   # {'h', 'e', 'l', 'o'}

# 注意：创建空集合必须使用 set()，不能使用 {}，因为 {} 表示空字典。
empty_set = set()
empty_dict = {}
print(type(empty_set))   # <class 'set'>
print(type(empty_dict))   # <class 'dict'>

# 集合中的元素不会重复，因此可以利用 set() 对列表等可迭代对象进行去重。
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)
print(sorted(unique_numbers))   # [1, 2, 3, 4, 5]

# 需要注意，转换为集合后，原有元素的排列顺序不会得到保证。如果需要对列表去重并保留原有顺序，可以使用：
numbers = [3, 1, 2, 3, 2, 4]
result = list(dict.fromkeys(numbers))
print(result)   # [3, 1, 2, 4]

# 集合中的元素必须是可哈希（Hashable）的对象。常见的可哈希对象包括整数、浮点数、字符串，以及所有成员都可哈希的元组。
my_set = {1, 3.14, "Python", (1, 2)}
print(len(my_set))  # 4

print("------------------------------------------------")

# 集合推导式
# 生成1到5的平方集合
squares = {x**2 for x in range(1, 6)}
print(sorted(squares))  # {1, 4, 9, 16, 25}

# 过滤字符串中的指定字符
letters = {
    x for x in "abracadabra"
    if x not in "abc"
}
print(sorted(letters))  # ['d', 'r']

# 集合添加元素
# 如果元素已经存在，集合不会发生变化，也不会报错。
thisset = {"Google", "Runoob", "Taobao"}
thisset.add("Facebook")
thisset.add("Google")
print(thisset)  # {'Runoob', 'Taobao', 'Google', 'Facebook'}

# 如果需要一次添加多个元素，可以使用 update()。
thisset = {1, 2, 3}
thisset.update([4, 5])
thisset.update((6, 7), {8, 9})
print(sorted(thisset))  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 注意：如果向 update() 传入字典，添加的是字典的键，而不是值。
s = {1, 2}
s.update({"a": 10, "b": 20})
print(sorted(s, key=str))    # [1, 2, 'a', 'b']

# 如果想添加字典的值，可以使用 dict.values()，前提是这些值可以作为集合元素。
s = {1, 2}
s.update({"a": 10, "b": 20}.values())
print(sorted(s))    # [1, 2, 10, 20]

# 移除集合元素
# remove() 用于删除指定元素。如果元素不存在，会抛出 KeyError 异常。
thisset = {"Google", "Runoob", "Taobao"}
thisset.remove("Runoob")
print(thisset)  # {'Google', 'Taobao'}

# discard() 同样用于删除指定元素，但如果元素不存在，不会抛出异常。
thisset.discard("Runoob")
print(thisset)  # {'Google', 'Taobao'}

# pop() 用于从集合中移除并返回一个任意元素。
thisset = {"Google", "Runoob", "Taobao"}
print(thisset.pop())  # 随机移除并返回一个元素
print(thisset)  # {'Google', 'Taobao'}

# 可以使用 len() 函数获取集合中的元素数量。
thisset = {"Google", "Runoob", "Taobao"}
print(len(thisset))  # 3

# 可以使用 clear() 方法删除集合中的所有元素。
thisset = {"Google", "Runoob", "Taobao"}
thisset.clear()
print(thisset)  # set()

# 可以使用 in 和 not in 运算符判断元素是否属于集合。
thisset = {"Google", "Runoob", "Taobao"}
print("Runoob" in thisset)  # True
print("Baidu" in thisset)  # False

# 除了普通集合 set，Python 还提供不可变集合 frozenset。
# 两者都具有元素不重复、无固定顺序等特点，但 frozenset 创建后不能添加或删除元素。
# 可以使用 frozenset() 创建不可变集合。
fs = frozenset([1, 2, 3, 4, 5])
print(fs)   # frozenset({1, 2, 3, 4, 5})
print(type(fs))   # <class 'frozenset'>
# frozenset 支持集合运算
b = frozenset([3, 4, 5])
print(sorted(fs | b))   # [1, 2, 3, 4, 5]
print(sorted(fs & b))   # [3, 4, 5]

# 由于 frozenset 本身可以作为可哈希对象使用，因此也可以将它作为其他集合的元素。
# 普通的 set 不能直接作为另一个集合的元素，但 frozenset 可以。
nested_set = {
    frozenset({1, 2}),
    frozenset({3, 4})
}
print(len(nested_set))  # 2