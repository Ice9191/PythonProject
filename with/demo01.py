# 在 Python 编程中，资源管理是一个重要但容易被忽视的环节。with 关键字为我们提供了一种优雅的方式来处理文件操作、数据库连接等需要明确释放资源的场景。
# with 是 Python 中的一个关键字，用于上下文管理协议（Context Management Protocol）。它简化了资源管理代码，特别是那些需要明确释放或清理的资源（如文件、网络连接、数据库连接等）。

# 传统资源管理的问题
file = open(r'aaa.txt', 'r')
try:
    content = file.read()
    print(content)
    # 处理文件内容
finally:
    file.close()
# 这种写法存在几个问题：
# 1. 容易忘记关闭资源：如果没有 try-finally 块，可能会忘记调用 close()
# 2. 代码冗长：简单的文件操作需要多行代码
# 3. 异常处理复杂：需要手动处理可能出现的异常

# with 语句的优势
# with 语句通过上下文管理协议（Context Management Protocol）解决了这些问题：
# 1. 自动资源释放：确保资源在使用后被正确关闭
# 2. 代码简洁：减少样板代码
# 3. 异常安全：即使在代码块中发生异常，资源也会被正确释放
# 4. 可读性强：明确标识资源的作用域

# with 语句的基本语法
# with expression [as variable]:
#     # 代码块
# expression 返回一个支持上下文管理协议的对象
# as variable 是可选的，用于将表达式结果赋值给变量
# 代码块执行完毕后，自动调用清理方法
with open(r'aaa.txt', 'r') as file:
    content = file.read()
    print(content)
# 文件已自动关闭

# 上下文管理协议
# with 语句背后是 Python 的上下文管理协议，该协议要求对象实现两个方法：
# 1. __enter__()：进入上下文时调用，返回值赋给 as 后的变量
# 2. __exit__()：退出上下文时调用，处理清理工作

# 异常处理机制
# __exit__() 方法接收三个参数：
# 1. exc_type：异常类型
# 2. exc_val：异常值
# 3. exc_tb：异常追踪信息
# 如果 __exit__() 返回 True，则表示异常已被处理，不会继续传播；返回 False 或 None，异常会继续向外传播。

# 文件操作
with open('input.txt', 'r') as infile, open('output.txt', 'w') as outfile:
    content = infile.read()
    outfile.write(content.upper())
    print("写入完成")

# 数据库连接
# import sqlite3
# with sqlite3.connect('database.db') as conn:
#     cursor = conn.cursor()
#     cursor.execute('select * from users')
#     results = cursor.fetchall()
# 连接自动关闭

# 线程锁
import threading
lock = threading.Lock()
with lock:
    # 临界区代码
    print("这段代码是线程安全的")

# 临时修改系统状态
import decimal
with decimal.localcontext() as ctx:
    ctx.prec = 42 # 临时设置高精度
    # 执行高精度计算
# 精度恢复原设置

# 创建自定义的上下文管理器
# 类实现方式
# 我们可以通过实现 __enter__ 和 __exit__ 方法创建自定义的上下文管理器
class Timer:
    def __enter__(self):
        import time
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.end = time.time()
        print(f"耗时: {self.end - self.start:.2f}秒")
        return False

# 使用示例
with Timer() as t:
    # 执行一些耗时操作
    sum(range(10))

# 使用 contextlib 模块
# Python 的 contextlib 模块提供了更简单的方式来创建上下文管理器
from contextlib import contextmanager

@contextmanager
def tag(name):
    print(f"<{name}>")
    yield
    print(f"</{name}>")

# 使用示例
with tag("h1"):
    print("这是一个标题")