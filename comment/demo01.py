# Python 的 Docstring（文档字符串）是一种特殊的注释，用于为函数、类、模块等添加文档说明。它类似于 Java 的 Javadoc，但更加强大和灵活。
# 与普通注释不同，Docstring 可以通过 __doc__ 属性直接访问，也可以使用 help() 函数查看。
# Docstring 使用三个双引号 """ 或三个单引号 ''' 包围，放在函数、类、模块的开头。
def add(a, b):
    """返回两数之和"""
    return a + b

# 通过__doc__属性访问
print(add.__doc__)  # 输出：返回两数之和
# 使用help()函数查看文档
help(add)
# 使用inspect模块提取文档，使用inspect.getdoc()获取文档
import inspect
print(inspect.getdoc(add))  # 输出：返回两数之和

print("---------------------------------------------")

# 对于复杂的函数，可以使用多行 Docstring
def calculate(a, b, operation="add"):
    """
    执行数学运算
    :param a: 第一个数字
    :param b: 第二个数字
    :param operation: 操作类型，可选"add", "subtract", "multiply"
    :return: 计算结果
    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    else:
        raise ValueError("不支持的操作")

# 查看完整文档
help(calculate)

print("-------------------------------------------------")

# Docstring 也可以用于类
class Person:
    """人物类，用于表示一个人的基本信息"""

    def __init__(self, name, age):
        """
        初始化人物对象
        :param name: 姓名
        :param age: 年龄
        """
        self.name = name
        self.age = age

    def introduce(self):
        """介绍这个人"""
        return f"我叫{self.name}，今年{self.age}岁"

# 访问类的文档
print(Person.__doc__)
# 访问方法的文档
print(Person.introduce.__doc__)