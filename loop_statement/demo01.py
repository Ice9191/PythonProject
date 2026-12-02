# 计算1到100的总和
from basic_grammar.demo01 import word

n = 100
sum = 0
counter = 1
while counter <= n:
    sum += counter
    counter += 1

print("1 到 %d 之和为: %d" % (n,sum))

# 无限循环
# 无限循环在服务器上客户端的实时请求非常有用。
# while True:
#     num = int(input("输入一个数字："))
#     print("你输入的数字是：", num)

# while 循环使用 else 语句
count = 0
while count < 5:
    print(count, "小于5")
    count += 1
else:
    print(count, "大于或等于5")

# for语句
sites = ["Baidu", "Google", "Runoob", "Taobao"]
for site in sites:
    print(site)

# 也可用于打印字符串中的每个字符
word = 'runoob'
for lettter in word:
    print(lettter)

# 整数范围值可以配合 range() 函数使用
for number in range(1,6):
    print(number)

# for...else 语句用于在循环结束后执行一段代码
for x in range(6):
    print(x)
else:
    print("Finally finished")

# 以下 for 实例中使用了 break 语句，break 语句用于跳出当前循环体，不会执行 else 子句
sites = ['baidu', 'google', 'runoob', 'taobao']
for site in sites:
    if site == 'runoob':
        print('菜鸟教程!')
        break
    print('循环数据' + site)
else:
    print('无循环数据')
print('完成循环')

# 结合 range() 和 len() 函数以遍历一个序列的索引
a = ['google', 'baidu', 'runoob', 'taobao', 'qq']
for i in range(len(a)):
    print(i, a[i])