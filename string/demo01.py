# 转义字符
# \(在行尾时)：续行符
print("line1\
line2 \
line3") # line1line2 line3

# \\：反斜杠符号
print("\\") # \

# \'：单引号
print('\'') # '

# \"：双引号
print("\"") # "

# \a：响铃
print('\a')

# \b：退格(Backspace)
print("Hello \b World") # Hello World

# \000：空
print("\000")

# \n：换行
print("\n")

# \v：纵向制表符
print("Hello \v World!")

# \t：横向制表符
print("Hello \t World")

# \r：回车，将\r后面的内容移到字符串开头，并逐一替换开头部分的字符，直至将\r后面的内容完全替换完成
print("hello\rworld")
print('google runoob taobao\r123456')

# \f：换页
print("hello \f world")

# 使用\r实现百分比进度
import time

# for i in range(101):    # 添加进度条图形和百分比
#     bar = '[' + '=' * (i//2) + ' ' * (50 - i//2) + ']'
#     print(f"\r{bar} {i:3}%", end='', flush=True)
#     time.sleep(0.05)
# print()

print("-----------------------------------------------")

a = 'hello'
b = 'python'

print("a+b输出结果：", a+b)
print("a*2输出结果：",a*2)
print("a[1]输出结果：",a[1])
print("a[1:4]输出结果：",a[1:4])

if("H" in a):
    print("H在变量a中")
else:
    print("H不在变量a中")

if("M" not in a):
    print("M不在变量a中")
else:
    print("M在变量a中")

print(r'\n')
print(R'\n')

# 字符串格式化
print("我叫 %s 今年 %d 岁！" % ('小明', 18))

print("-----------------------------------")

# 字符串内建函数
# capitalize()：将字符串的第一个字符转换为大写
str = 'hello world!'
print(str.capitalize())

# center(width,fillchar)：返回一个指定的宽度width居中的字符串，fillchar为填充的字符，默认为空格
str = 'runooob'
print(str.center(9, '/'))   # /runooob/

# count(str,beg=0,end=len(string))：返回str在string里面出现的次数，如果beg或者end指定则返回指定范围内str出现的次数
str = 'nidsaodasnwoa'
print(str.count('a',4,5))   # 1

# find(str,beg=0,end=len(stirng))：检测str是否包含在字符串中，如果指定范围beg和end，则检查是否包含在指定范围内，如果包含返回开始的索引值，否则返回-1
str = 'asadfdgjk'
print(str.find('f'))    # 4

# index(str,beg=0,end=len(string))：跟find()方法一样，只不过如果str不在字符串中会报一个异常
str = 'asadfdgjk'
# print(str.index('m'))

# isalnum()：检查字符串是否由字母和数字组成，即字符串中的所有字符都是字母或数字。如果字符串至少有一个字符，并且所有字符都是字母或数字，则返回True；否则返回False
str = 'qw@'
print(str.isalnum())    # False

# isalpha()：如果字符串至少有一个字符并且所有字符都是字母或中文字则返回True，否则返回False
str = '123'
print(str.isalpha())    # False

# isdigit()：如果字符串只包含数字则返回True；否则返回False
str = '123a'
print(str.isdigit())    # False

# islower()：如果字符串中包含至少一个区分大小写的字符，并且所有这些字符都是小写，则返回True，否则返回False
str = "abc"
print(str.islower())    # True

# isnumeric：如果字符串中只包含数字字符，则返回True，否则返回False
str = "123a"
print(str.isnumeric())    # False

# isspace()：如果字符串中只包含空白，则返回True，否则返回False
str = "   "
print(str.isspace())    # True

# istitle()：如果字符串是标题化的则返回True，否则返回False
str = "Hello World!"
print(str.istitle())    # True

# isupper()：如果字符串中包含至少一个区分大小写的字符，并且所有这些字符都是大写，则返回True，否则返回False
str = "HELLO"
print(str.isupper())    # True

# join(seq)：以指定字符串作为分隔符，将seq中所有元素合并为一个新的字符串
str = "-"
seq = ("a", "b", "c")
print(str.join(seq))    # a-b-c

# len(string)：返回字符串的长度
str = "hello world!"
print(len(str)) # 12

# ljust(width,[fillchar])：返回一个原字符串左对齐，并使用fillchar填充至长度width的新字符串，fillchar默认为空格
str = "hello"
print(str.ljust(10,'*'))   # hello*****

# lower()：转换字符串中所有大写字符为小写
str = "HELLO WORLD!"
print(str.lower())    # hello world!

# lstrip()：截掉字符串左边的空格或指定字符
str = "    hello world   "
print(str.lstrip())   # "hello world "

# maketrans()：创建字符映射的转换表，对于接受两个参数的最简单的调用方式，第一个参数是字符串，表示需要转换的字符，第二个参数也是字符串表示转换的目标
str = "hello world!"
intab = "aeiou"
outtab = "12345"
trantab = str.maketrans(intab, outtab)
print(str.translate(trantab))   # h2ll4 w4rld!

# max(str)：返回字符串str中最大的字母
str = "abc"
print(max(str))   # c

# min(str)：返回字符串str中最小的字母
str = "abc"
print(min(str))   # a

# replace(old,new,max)：把将字符串中的old替换成new，如果max指定，则替换不超过max次
str = "hello world world world"
print(str.replace("world", "runoob", 2))   # hello runoob runoob world

# rfind(str,beg=0,end=len(string))：类似于find()函数，不过是从右边开始查找
str = "hello world!"
print(str.rfind("o"))    # 7

# rindex(str,beg=0,end=len(string))：类似于index()，不过是从右边开始
str = "hello world!"
print(str.rindex("o"))    # 7

# rjust(width,fillchar)：返回一个原字符串右对齐，并使用fillchar(默认空格)填充至长度width的新字符串
str = "hello"
print(str.rjust(10,'*'))   # "*****hello"

# rstrip()：删除字符串末尾的空格或指定字符
str = "    hello world   "
print(str.rstrip())   # "    hello world"

# split(str="",num=string.count(str))：以str为分隔符截取字符串，如果num有指定值，则仅截取num+1个字符串
str = "hello-world!-run"
print(str.split("-",1))   # ['hello', 'world!-run']

# splitlines(keepends)：按照行('\r', '\r\n', '\n')分隔，返回一个包含各行作为元素的列表，如果参数keepends为False，不包含换行符，如果为True，则保留换行符
str = "hello world!\nrunoob"
print(str.splitlines())   # ['hello world!', 'runoob']
print(str.splitlines(True))   # ['hello world!\n', 'runoob']

# startswith(substr,beg=0,end=len(string))：检查字符串是否以指定子字符串substr开始，是则返回True，否则返回False。如果beg和end指定值，则在指定范围内检查
str = "hello world!"
print(str.startswith("he"))    # True

# strip()：在字符串上执行lstrip()和rstrip()
str = "    hello world   "
print(str.strip())  # "hello world"

# swapcase()：将字符串中大写转换为小写，小写转换为大写
str = "Hello World!"
print(str.swapcase())   # hELLO wORLD!

# title()；返回“标题化”的字符串，就是说所有单侧都是以大写开始，其余字母均为小写
str = "hello world!"
print(str.title())    # Hello World!

# translate(table,deletechars="")：根据table给出的表(包含256个字符)转换string的字符，要过滤掉的字符放到deletechars参数中
