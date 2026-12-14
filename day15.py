# day15.py —— W3 / D1
# 主题：面向对象进阶
#
# W2 你已经会用类了（Node / LinkedList / HashMap）。
# 今天补的是"让类的行为像内置类型"的那部分：
#   - 继承：在已有类上扩展，而不是复制
#   - 魔术方法：让对象支持 str()、==、len()、for、[] 这些操作
#   - 属性：把校验逻辑藏在属性后面
#   - dataclass：少写样板代码
#
# 一句话判断标准：**写完的类，用起来要像 Python 自带的类型。**
#
#   python day15.py


# ---------------------------------------------------------------- Q1
# 写 Account 类：
#   __init__(name, balance=0)：balance 存在 self._balance 里
#   deposit(amount) -> 新余额：amount <= 0 抛 ValueError
#   withdraw(amount) -> 新余额：余额不足抛 ValueError("余额不足")
#   __str__  → "张三: 100.00 元"
#   __repr__ → "Account('张三', 100.0)"
#   __eq__   → 名字和余额都相同才算相等；和其他类型比较返回 NotImplemented
# TODO
class Account:
    def __init__(self, name, balance=0):
        self.name = name
        self._balance = balance

    def __str__(self):
        raise NotImplementedError

    def __repr__(self):
        raise NotImplementedError

    def __eq__(self, other):
        raise NotImplementedError

    def deposit(self, amount):
        """存入，返回新余额。"""
        raise NotImplementedError

    def withdraw(self, amount):
        """取出，返回新余额。余额不足抛 ValueError。"""
        raise NotImplementedError


# ---------------------------------------------------------------- Q2
# 写 SavingsAccount(Account)：
#   __init__(name, balance=0, rate=0.02)
#   add_interest() -> 新余额：余额增加 balance * rate
# 要求用 super().__init__ 复用父类的初始化，只写"多出来的部分"。
#
# 思考（写注释）：为什么 SavingsAccount 的 __str__ 不用重写？
# TODO
class SavingsAccount(Account):
    def __init__(self, name, balance=0, rate=0.02):
        raise NotImplementedError

    def add_interest(self):
        raise NotImplementedError


# ---------------------------------------------------------------- Q3
# Playlist 类：让对象支持 len()、[]、in、for
#   __init__(name)
#   add(song) 追加一首歌
#   __len__ / __getitem__ / __contains__
# __getitem__ 支持整数下标，顺便支持切片（直接交给内部 list 即可）
# TODO
class Playlist:
    def __init__(self, name):
        self.name = name
        self._songs = []

    def add(self, song):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def __getitem__(self, index):
        raise NotImplementedError

    def __contains__(self, song):
        raise NotImplementedError


# ---------------------------------------------------------------- Q4
# 给 Account 加一个带校验的属性 balance，内部用 self._balance：
#   @property
#   def balance(self): return self._balance
#   @balance.setter：赋值负数时抛 ValueError("余额不能为负")
# 为的是让 a.balance = x 时能校验，同时外部读到的永远是合法余额。
# 然后检查：deposit / withdraw / __str__ 都要能正常用 balance。
# TODO


# ---------------------------------------------------------------- Q5
# 用 dataclasses.dataclass 重写 Contact：
#   Contact(name, phone, email="")
# 要求：自动生成 __init__ / __repr__ / __eq__，不用手写；
#       再加一个方法 label() -> "张三 (13800000000)"
# TODO
from dataclasses import dataclass


@dataclass
class Contact:
    name: str
    phone: str
    email: str = ""

    def label(self):
        raise NotImplementedError


# ---------------------------------------------------------------- Q6（思考题，只写注释）
# __str__ 和 __repr__ 有什么区别？什么时候该各自返回什么？
# 提示：print() 用哪个？交互式命令行里敲对象名用哪个？调试时想看哪个？
# TODO


# ================================================================ 自测
if __name__ == "__main__":
    a = Account("张三", 100)
    assert a.deposit(50) == 150
    assert a.withdraw(30) == 120
    assert str(a) == "张三: 120.00 元", f"__str__ 不对: {str(a)!r}"
    assert repr(a) == "Account('张三', 120.0)", f"__repr__ 不对: {repr(a)!r}"
    assert a == Account("张三", 120)
    assert a != Account("李四", 120)
    assert (a == "张三") is False, "和其他类型比较应为 False"

    try:
        a.withdraw(9999)
        raise AssertionError("余额不足应抛 ValueError")
    except ValueError:
        pass
    try:
        a.deposit(-1)
        raise AssertionError("存负数应抛 ValueError")
    except ValueError:
        pass

    s = SavingsAccount("李四", 1000, 0.05)
    assert s.add_interest() == 1050
    assert isinstance(s, Account), "SavingsAccount 应该是 Account 的子类"

    p = Playlist("通勤")
    p.add("A"); p.add("B"); p.add("C")
    assert len(p) == 3
    assert p[0] == "A"
    assert p[-1] == "C"
    assert p[0:2] == ["A", "B"], "切片要能透传"
    assert "B" in p
    assert "Z" not in p

    c = Contact("张三", "13800000000")
    assert c.label() == "张三 (13800000000)"
    assert c == Contact("张三", "13800000000"), "dataclass 自动生成 __eq__"
    assert Contact("张三", "138").email == ""

    a.balance = 200
    assert a.balance == 200
    try:
        a.balance = -5
        raise AssertionError("setter 应该拒绝负数")
    except ValueError:
        pass

    print("== day15 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day15: 面向对象进阶' ===")
