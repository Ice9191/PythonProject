# 字典
my_dict = {'name':'runoob', 'likes':123, 98.6:37}
empty_dict = {}
print(empty_dict)   # {}
print(len(empty_dict))  # 0
print(type(empty_dict)) # <class 'dict'>

# 使用内建函数dict()创建字典
empty_dict = dict()

# 访问字典里的值
print(my_dict['name'])  # runoob
print(my_dict[98.6])  # 37

# 修改字典
tinydict = {'Name': 'Runoob', 'Age': 7, 'Class': 'First'}
tinydict['Age'] = 18
tinydict['School'] = "菜鸟教程"
print(tinydict) # {'Name': 'Runoob', 'Age': 18, 'Class': 'First', 'School': '菜鸟教程'}

# 删除字典元素
del tinydict['Name']
print(tinydict)  # {'Age': 18, 'Class': 'First', 'School': '菜鸟教程'}
tinydict.clear()
print(tinydict)  # {}
del tinydict

# 不允许同一个键出现两次。创建时如果同一个键被赋值两次，后一个值会被记住
tinydict = {'Name': 'Runoob', 'Age': 7, 'Name': '小菜鸟'}
print ("tinydict['Name']: ", tinydict['Name'])

# 键必须不可变，所以可以用数字，字符串或元组充当，而用列表就不行
tinydict = {('Name', 'Food'): 'Runoob', 'Age': 7}
print(tinydict) # {('Name', 'Food'): 'Runoob', 'Age': 7}

print("----------------------------------------------------------")

# len(dict)：计算字典元素个数，即键的总数
tinydict = {'Name': 'Runoob', 'Age': 7, 'Class': 'First'}
print(len(tinydict))    # 3

# str(dict)：输出字典，可以打印的字符串表示
print(type(str(tinydict)))  # <class 'str'>

# type(variable)：返回输入的变量类型，如果变量是字典就返回字典类型
print(type(tinydict))  # <class 'dict'>

print("-------------------------------------------------------")

# dict.clear()：删除字典内所有元素
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
test_dict.clear()
print(test_dict)    # {}

# dict.copy()：返回一个字典的浅复制
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
test_dict_copy = test_dict.copy()
print(test_dict_copy)   # {'name':'张三', 'age':18, 'sex':'男'}
print(id(test_dict), id(test_dict_copy))    # 1526996998848 1526996987520

# dict.fromkeys()：创建一个新字典，以序列seq中元素做字典的键，val为字典所有键对应的初始值
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
test_dict_fromkeys = dict.fromkeys(test_dict, '18')
print(test_dict_fromkeys)   # {'name': '18', 'age': '18', 'sex': '18'}

# dict.get(key,default=None)：返回指定键的值，如果键不在字典中返回default设置的默认值
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
print(test_dict.get('name'))    # 张三
print(test_dict.get('age'))     # 18
print(test_dict.get('sex'))     # 男
print(test_dict.get('gender'))  # None
print(test_dict.get('gender', '男'))  # 男

# key in dict：如果键在字典dict里返回true，否则返回false
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
print('name' in test_dict)  # True
print('gender' in test_dict)  # False

# dict.items()：以列表返回一个视图对象
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
print(test_dict.items())  # dict_items([('name', '张三'), ('age', 18), ('sex', '男')])

# dict.setdefault(key,default=None)：和get()类似，但如果键不存在于字典中，将会添加键并将值设为default
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
print(test_dict.setdefault('name', '18'))  # 张三
print(test_dict.setdefault('gender', '18'))  # 18
print(test_dict)  # {'name': '张三', 'age': 18, 'sex': '男', 'gender': '18'}

# dict.update(dict2)：把字典dict2的键/值对更新到dict里
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
test_dict.update({'name':'李四', 'age':19, 'gender':'女'})
print(test_dict)    # {'name': '李四', 'age': 19, 'sex': '男', 'gender': '女'}

# dict.values()：返回一个视图对象
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
print(test_dict.values())   # dict_values(['张三', 18, '男'])

# dict.pop(key,[default])：删除字典key(键)所对应的值，返回被删除的值
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
print(test_dict.pop('name'))    # 张三
print(test_dict.pop('gender', '不存在这个键'))  # 不存在这个键
print(test_dict)  # {'age': 18, 'sex': '男'}

# dict.popitem()：返回并删除字典中的最后一对键和值
test_dict = {'name':'张三', 'age':18, 'sex':'男'}
print(test_dict.popitem())  # ('sex', '男')
print(test_dict)  # {'name': '张三', 'age': 18}
