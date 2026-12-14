# day19.py —— W3 / D5
# 主题：异常体系 + 上下文管理器 + unittest + 配置
#
# 前四天写的都是"功能"，今天写的是"工程"：
#   1. 自定义异常：让调用方知道"到底哪里错了"，而不是一个笼统的 Exception
#   2. 上下文管理器：with 语句背后是什么
#   3. unittest：标准库的测试框架，W4 之后会用 pytest，但原理一样
#   4. 配置：从环境变量读，别把路径写死在代码里
#
#   python day19.py

import os
import time
import unittest

# ---------------------------------------------------------------- Q1
# 定义异常体系：
#   class LedgerError(Exception): ...        # 根异常
#   class InvalidAmountError(LedgerError): ...
#   class InvalidDateError(LedgerError): ...
# 要求：调用方只 catch LedgerError 就能接住所有子类异常。
# TODO


# ---------------------------------------------------------------- Q2
# 写 check_amount(amount)：
#   amount 不是数字 → 抛 InvalidAmountError（提示"金额必须是数字"）
#   amount <= 0      → 抛 InvalidAmountError（提示"金额必须大于 0"）
#   否则正常返回
# 写 check_date(date_str)：
#   用 day17.parse_date，把 ValueError 转成 InvalidDateError
#   **保留原始异常**：raise InvalidDateError(...) from e
#   思考：为什么要 from e？（写注释）
# TODO
def check_amount(amount):
    raise NotImplementedError


def check_date(date_str):
    raise NotImplementedError


# ---------------------------------------------------------------- Q3
# 写 contextmanager 版计时器：
#   from contextlib import contextmanager
#
#   @contextmanager
#   def timer(label="用时"):
#       start = time.perf_counter()
#       yield
#       print(f"{label}: {time.perf_counter() - start:.4f}s")
#
# 要求：无论 with 块里是否抛异常，都能正确收尾（用 try/finally）。
# 然后写一句 with timer(): 的用法示例。
# TODO


# ---------------------------------------------------------------- Q4
# 用 unittest 给 check_amount 写测试：
#   class TestCheckAmount(unittest.TestCase):
#       def test_ok(self): ...
#       def test_negative(self): self.assertRaises(InvalidAmountError, check_amount, -1)
#       def test_not_number(self): ...
# 写在下面的“自测”区里，并用 unittest.TextTestRunner(...).run(...) 跑。
# TODO


# ---------------------------------------------------------------- Q5
# 写 get_data_file() -> str：
#   优先读环境变量 LEDGER_FILE；
#   没有就用默认值 "ledger.json"（或者更稳：Path.home() / ".ledger.json"）
# 提示：os.environ.get("LEDGER_FILE", "ledger.json")
# TODO
def get_data_file():
    raise NotImplementedError


# ---------------------------------------------------------------- Q6（思考题，只写注释）
# try / except / else / finally 四个子句各自在什么时候执行？
# 写一句：如果 with 块里 raise 了，@contextmanager 里的 finally 还会跑吗？
# TODO


# ================================================================ 自测
if __name__ == "__main__":
    # 1) 异常体系：子类能被根类接住
    try:
        raise InvalidAmountError("负数")
    except LedgerError as e:
        assert isinstance(e, InvalidAmountError)

    assert issubclass(InvalidAmountError, LedgerError)

    # 2) 校验函数
    check_amount(10)
    try:
        check_amount(-1)
        raise AssertionError("负数应抛 InvalidAmountError")
    except InvalidAmountError:
        pass
    try:
        check_amount("abc")
        raise AssertionError("非数字应抛 InvalidAmountError")
    except InvalidAmountError:
        pass
    try:
        check_date("2026/12/01")
        raise AssertionError("非法日期应抛 InvalidDateError")
    except InvalidDateError as e:
        assert e.__cause__ is not None, "要用 raise ... from e 保留原因"

    # 3) 上下文管理器
    with timer("求和"):
        sum(range(100000))

    # 4) 配置
    old = os.environ.pop("LEDGER_FILE", None)
    assert get_data_file() == "ledger.json"
    os.environ["LEDGER_FILE"] = "custom.json"
    assert get_data_file() == "custom.json"
    if old is not None:
        os.environ["LEDGER_FILE"] = old
    else:
        os.environ.pop("LEDGER_FILE", None)

    # 5) unittest
    suite = unittest.TestLoader().loadTestsFromName("TestCheckAmount")
    result = unittest.TextTestRunner(verbosity=0).run(suite)
    assert result.wasSuccessful(), "unittest 没通过"

    print("== day19 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day19: 异常/上下文/unittest/配置' ===")
