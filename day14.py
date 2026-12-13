# day14.py —— W2 / D7
# 主题：复盘日
#
# 今天不写新功能，只做四件事：补测试、填复杂度表、重写最难的一题、写坑点。
# 每周的这一天，比前面六天加起来更决定你下周的速度。
#
#   python day14.py


# ---------------------------------------------------------------- Q1
# 填复杂度总表：把本周写过的结构和方法全列出来。
# 想不起来的，回去看自己的代码——这个动作本身就是在复习。
#
# 格式：方法名 | 时间复杂度 | 空间复杂度 | 备注
#append|O(n)|O(1)|链表追加
#insert|O(n)|O(1)|链表插入
#delete|O(n)|O(1)|链表删除
#reverse|O(n)|O(1)|链表原地反转
#is_balance|O(n)|O(n)|括号匹配函数
#push&pop&is_empty|O(1)|O(1)|队列基本功能函数
#hash_str|O(1)|O(1)|哈希映射函数
#put&get&delete|O(1)|O(1)|哈希表基本操作
#_resize|O(n)|O(n)|哈希表扩容
#build_tree&preorder&inorder&postorder|O(n)|O(n)|建树和三种遍历
#tree_height|O(n)|O(h)|h为树高
#find|O(n)|O(h)
#tree_size|O(n)|O(n)
#is_bst|O(n)|O(n)|空间可通过提前返回优化为O(h)
#insertion_sort|O(n^2)|O(1)
#merge_sort|O(nlog n)|O(n)
#quick_sort|O(nlog n)|O(n)

# ---------------------------------------------------------------- Q2
# 补测试：给下面三种情况各补至少 2 条断言（写在自测区）
#   ① 空结构：空链表 to_list()、空栈 pop()、空树 preorder()
#   ② 单元素：只有一个节点的链表反转
#   ③ 边界：哈希表扩容那一瞬间、树只有左孩子
#
# 目的：你上周的 bug 全出在"想不全边界"，这周开始用测试把它补上。
# ① 空结构
from data_structures import TreeNode, LinkedList, HashMap
from day11 import tree_height,preorder

assert LinkedList().to_list() == []
assert tree_height(None) == 0
assert preorder(None) == []          # 你原来的实现会在 None 上炸

# ② 单元素
one = LinkedList(); one.append(1); one.reverse()
assert one.to_list() == [1]

# ③ 边界
h = HashMap(4)
for k in "abc":
    h.put(k, k)
assert h.capacity == 4          # 3/4 = 0.75，不扩

h.put("d", "d")
assert h.capacity == 4          # 4/4 = 1.0 但检查发生在插入前，仍不扩
assert len(h) == 4

h.put("e", "e")
assert h.capacity == 8          # 这次才扩
assert all(h.get(k) == k for k in "abcde")    # 重哈希没丢数据
left = TreeNode(1); left.left = TreeNode(2)
assert preorder(left) == [1, 2]
assert tree_height(left) == 2


# ---------------------------------------------------------------- Q3
# 重写最难的那一个（大概率是哈希表扩容，或者 is_bst）。
# 关掉原来的文件，从空白开始，看能不能在 20 分钟内写出来。
# 写不出来的部分，就是你还没真懂的部分——记下来，明天问。
# hash表扩容
def hash_resize(self):
        old_pairs = [pair for bucket in self.buckets for pair in bucket]
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        self.size = 0
        for k,v in old_pairs:
            index = self._index(k)
            self.buckets[index].append((k,v))
            self.size += 1


# ---------------------------------------------------------------- Q4
# 写 3 条"技术型"坑点：现象（哪一行、报什么错、输出什么怪东西）+ 原因 + 避免。
#
# 上周你写的是"审题不仔细""命名不好"这种态度型坑，面试时没有信息量。
# 这周要写到语言机制层面，比如：引用传递、可变默认参数、浅拷贝、可变对象做 key。
"""
1. 现象：load_contacts 读到坏 JSON 时崩 UnboundLocalError: cannot access local variable 'contacts'
   原因：删掉了兜底的 contacts = []，except 里 return contacts 时它从未被赋值
   避免：except 分支一律 return 常量（如 []），不依赖任何中间变量

2. 现象：build_tree 遇到 None 后终端卡死，没有输出
   原因：if values[count] is None: continue 跳过了循环体末尾的 count += 1
   避免：推进语句紧跟取值执行；或者把条件反过来写，不用 continue

3. 现象：_resize 之后 size 正常、数据全没，且不报错
   原因：边遍历 self.buckets 边 del，列表缩短导致迭代提前结束
   避免：先把元素摊平取出，再新建容器重建
1.将自己写的对象可迭代处理时直接用yield赋值
2.python中的变量都是像指针一样，指向一个对象，赋值时只是改变指向。同时python有不可变和可变对象，变量指向不可变对象时，赋值相当于重新绑定对象，
而指向可变对象时，不同变量共享引用，改一个则全改，想要复制值要用copy，浅拷贝用copy，深拷贝用deepcopy
3.python规定只有可哈希对象能作key，相当于不可变对像，而且嵌套时，内层对象也要求不可变
"""


# ---------------------------------------------------------------- Q5
# 更新 README：
#   ① 进度表把 W2 标成「已完成」
#   ② 目录表补上 day08–day14 和 data_structures.py
#   ③ 日志里写一行这周的收获（不超过 30 字）
#
# 然后跑一遍 git log，确认这周有 7 条提交、每条都说清了当天做了什么。



# ---------------------------------------------------------------- Q6
# 下周预告：W3 是"面向对象 + 标准库"，重点会从"数据结构"转向"写能用的工具"：
#   pathlib 整理文件、argparse 写命令行、logging 记日志、datetime 处理时间、
#   最后做一个能天天用的命令行工具。
# 你现在最想用它解决什么重复劳动？写一行。
#下载文件夹里几百个文件要按类型整理,想自动分类



print("=== 收工：git add . && git commit -m 'day14: W2 复盘' ===")
