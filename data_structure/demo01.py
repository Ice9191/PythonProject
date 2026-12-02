# 将列表当做栈使用
# 在 Python 中，可以使用列表（list）来实现栈的功能。栈是一种后进先出（LIFO, Last-In-First-Out）数据结构，意味着最后添加的元素最先被移除。列表提供了一些方法，使其非常适合用于栈操作，特别是 append() 和 pop() 方法。
# 用 append() 方法可以把一个元素添加到栈顶，用不指定索引的 pop() 方法可以把一个元素从栈顶释放出来。
# 栈操作：
# 压入（Push）: 将一个元素添加到栈的顶端。
# 弹出（Pop）: 移除并返回栈顶元素。
# 查看栈顶元素（Peek/Top）: 返回栈顶元素而不移除它。
# 检查是否为空（IsEmpty）: 检查栈是否为空。
# 获取栈的大小（Size）: 获取栈中元素的数量。

# 1、创建一个空栈
stack = []

# 2、压入（Push）操作：使用 append() 方法将元素添加到栈的顶端
stack.append(1)
stack.append(2)
stack.append(3)
print(stack)    # [1, 2, 3]

# 3、弹出（Pop）操作：使用 pop() 方法移除并返回栈顶元素
top_element = stack.pop()
print(top_element)  # 3
print(stack)    # [1, 2]

# 4、查看栈顶元素（Peek/Top）：直接访问列表的最后一个元素（不移除）
top_element = stack[-1]
print(top_element)  # 2

# 5、检查是否为空（IsEmpty）
is_empty = len(stack) == 0
print(is_empty) # False

# 6、获取栈的大小（Size）：使用 len() 函数获取栈中元素的数量
size = len(stack)
print(size) # 2

print("------------------------------------------")

# 以下是一个完整的实例，展示了如何使用上述操作来实现一个简单的栈：
class Stack:
    def __init__(self):
        self.stack = []

    def push(self, item):
        self.stack.append(item)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        else:
            raise IndexError("pop from empty stack")

    def peek(self):
        if not self.is_empty():
            return self.stack[-1]
        else:
            raise IndexError("peek from empty stack")

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)

# 使用示例
stack = Stack()
stack.push(1)
stack.push(2)
stack.push(3)
print("栈顶元素:", stack.peek())  # 输出: 栈顶元素: 3
print("栈大小:", stack.size())    # 输出: 栈大小: 3
print("弹出元素:", stack.pop())  # 输出: 弹出元素: 3
print("栈是否为空:", stack.is_empty())  # 输出: 栈是否为空: False
print("栈大小:", stack.size())    # 输出: 栈大小: 2
stack.pop()
stack.pop()
print("栈是否为空:", stack.is_empty())  # 输出: 栈是否为空: True

print("----------------------------------------------")

# 将列表当作队列使用
# 在 Python 中，列表（list）可以用作队列（queue），但由于列表的特点，直接使用列表来实现队列并不是最优的选择。
# 队列是一种先进先出（FIFO, First-In-First-Out）的数据结构，意味着最早添加的元素最先被移除。
# 使用列表时，如果频繁地在列表的开头插入或删除元素，性能会受到影响，因为这些操作的时间复杂度是 O(n)。为了解决这个问题，Python 提供了 collections.deque，它是双端队列，可以在两端高效地添加和删除元素。
# 使用 collections.deque 实现队列
# collections.deque 是 Python 标准库的一部分，非常适合用于实现队列。
# 以下是使用 deque 实现队列的示例：
from collections import deque

# 创建一个空队列
queue = deque()

# 向队尾添加元素
queue.append('a')
queue.append('b')
queue.append('c')

print("队列状态：", queue)   # 队列状态： deque(['a', 'b', 'c'])

# 从队首移除元素
first_element = queue.popleft()
print("移除的元素：", first_element)  # 移除的元素： a
print("队列状态：", queue)   # 队列状态： deque(['b', 'c'])

# 查看队首元素(不移除)
font_element = queue[0]
print("队首元素：", font_element)    # 队首元素： b

# 检查队列是否为空
is_empty = len(queue) == 0
print("队列是否为空：", is_empty)  # 队列是否为空： False

# 获取队列大小
size = len(queue)
print("队列大小：", size)  # 队列大小： 2

# 列表推导式
# 列表推导式提供了从序列创建列表的简单途径。通常应用程序将一些操作应用于某个序列的每个元素，用其获得的结果作为生成新列表的元素，或者根据确定的判定条件创建子序列。
# 每个列表推导式都在 for 之后跟一个表达式，然后有零到多个 for 或 if 子句。返回结果是一个根据表达从其后的 for 和 if 上下文环境中生成出来的列表。如果希望表达式推导出一个元组，就必须使用括号。
# 这里我们将列表中每个数值乘三，获得一个新的列表：
vec = [2,4,6]
new_vec = [3*x for x in vec]
print(new_vec)  # [6, 12, 18]
print([[x, x**2] for x in vec]) # [[2, 4], [4, 16], [6, 36]]

# 这里我们对序列里每一个元素逐个调用某方法：
freshfruit = ['  banana  ', '    loganberry  ', ' passion fruit  ']
print([weapon.strip() for weapon in freshfruit])    # ['banana', 'loganberry', 'passion fruit']

# 我们可以用 if 子句作为过滤器：
print([3*x for x in vec if x>3])    # [12, 18]
print([3*x for x in vec if x<2])    # []

# 以下是一些关于循环和其它技巧的演示：
vec1 = [2,4,6]
vec2 = [4,3,-9]
print([x*y for x in vec1 for y in vec2])    # [8, 6, -18, 16, 12, -36, 24, 18, -54]
print([x+y for x in vec1 for y in vec2])    # [6, 5, -7, 8, 7, -5, 10, 9, -3]
print([vec1[i]*vec2[i] for i in range(len(vec1))])  # [8, 12, -54]