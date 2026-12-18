# day18.py —— W3 / D4
# 主题：argparse + logging
#
# 今天把 day17 的数据层包成命令行工具：
#   python day18.py add 12.5 --category food --note 午饭
#   python day18.py list
#   python day18.py sum
#   python day18.py -v add 8 --category transport
#
# 两个新东西：
#   argparse —— 把 argv 解析成参数对象
#   logging  —— 比 print 更适合记录 "程序在干什么"
#
#   python day18.py --help
#   python day18.py

import argparse
import logging
import sys
from datetime import date
from logging import basicConfig

from day17 import add_record, load_records, save_records, summarize_by_category

DEFAULT_FILE = "ledger.json"

# ---------------------------------------------------------------- Q1
# 写 setup_logging(verbose=False)：
#   basicConfig(level=DEBUG if verbose else INFO,
#               format="%(asctime)s %(levelname)s %(message)s")
#   日志默认输出到 stderr，不要往 stdout 打（stdout 留给成果输出）
def setup_logging(verbose=False):
    basicConfig(level=logging.DEBUG if verbose else logging.INFO,
                format="%(asctime)s - %(levelname)s - %(message)s")

# ---------------------------------------------------------------- Q2
# 写 build_parser() -> argparse.ArgumentParser：
#   全局参数：-v / --verbose（action="store_true"）
#   子命令：
#     add  amount --category food --date YYYY-MM-DD --note 文本 --file ledger.json
#     list [--file ledger.json]
#     sum  [--file ledger.json]
#   要求：没有子命令时报错（subparsers 的 required=True）
#
#   下面给了 add 的完整写法当范例，照葫芦画瓢补 list 和 sum。
def build_parser():
    parser = argparse.ArgumentParser(prog="ledger", description="一个最小的记账本")
    parser.add_argument("-v", "--verbose", action="store_true", help="输出调试日志")

    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="添加一条记录")
    p_add.add_argument("amount", type=float, help="金额（正数）")
    p_add.add_argument("--category", default="other", help="分类")
    p_add.add_argument("--date", default=None, help="YYYY-MM-DD，默认今天")
    p_add.add_argument("--note", default="", help="备注")
    p_add.add_argument("--file", default=DEFAULT_FILE, help="数据文件")

    p_list = sub.add_parser("list",help="输出记录为列表")
    p_list.add_argument("--file", default=DEFAULT_FILE)

    p_sum = sub.add_parser("sum",help="账本金额求和")
    p_sum.add_argument("--file", default=DEFAULT_FILE)

    return parser



# ---------------------------------------------------------------- Q3
# 写 cmd_add(args) -> int：
#   - 读 args.file 里的记录（load_records）
#   - 日期默认用今天 date.today().isoformat()
#   - 调 add_record，校验失败（ValueError）返回 1 并打印原因
#   - 保存（save_records），返回 0
#   - 用 logging.info 记录一条 "已添加 ..."
# TODO
def cmd_add(args):
    records = load_records(args.file)
    try:
        add_record(records,args.date or date.today().isoformat(),args.amount, args.category, args.note)
    except ValueError as e:
        print(f"添加失败:{e}")
        return 1

    save_records(records,args.file)
    logging.info(f"已添加{args.amount}元({args.category})")
    return 0

# ---------------------------------------------------------------- Q4
# 写 cmd_list(args) -> int 和 cmd_sum(args) -> int：
#   list：打印每条记录，没有记录时打印"暂无记录"
#   sum ：打印总额 + 按分类的汇总
#   都返回 0
def cmd_list(args):
    records = load_records(args.file)
    if not records:
        print("暂无记录")
    else:
        for record in records:
            print(record)
    return 0

def cmd_sum(args):
    records = load_records(args.file)
    sum_ = 0
    for record in records:
        sum_ += record["amount"]
    print(f"总金额为:{sum_}")
    print(summarize_by_category(records))
    return 0


# ---------------------------------------------------------------- Q5
# 写 run(args) -> int：按 args.command 分发到 cmd_add / cmd_list / cmd_sum
# 写 main(argv=None) -> int：
#   parser = build_parser()
#   args = parser.parse_args(argv)
#   setup_logging(args.verbose)
#   return run(args)
# 最后 if __name__ == "__main__": sys.exit(main())
def run(args):
    if args.command == "add":
        return cmd_add(args)
    elif args.command == "list":
        return cmd_list(args)
    elif args.command == "sum":
        return cmd_sum(args)

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    setup_logging(args.verbose)
    return run(args)


# ---------------------------------------------------------------- Q6（思考题，只写注释）
# 为什么日志用 logging 而不是 print？至少写三条区别。
# 提示：开关、级别、输出位置、格式、库的作者能不能控制主程序的 print。
"""
logging能查看不同的等级，print不行
logging能在输入参数时改变查看的等级，print只能删掉代码重写
logging输出在stderr流，而print输出在stdout流
"""

# ================================================================ 自测
if __name__ == "__main__":
    if len(sys.argv) > 1:          # 带参数时走命令行，不带参数时跑自测
        sys.exit(main())

    import tempfile, os

    tmp = os.path.join(tempfile.gettempdir(), "test_ledger_cli.json")
    if os.path.exists(tmp):
        os.remove(tmp)

    # 解析参数
    p = build_parser()
    args = p.parse_args(["add", "12.5", "--category", "food", "--file", tmp])
    assert args.command == "add"
    assert args.amount == 12.5 and args.category == "food"
    assert args.file == tmp

    args_list = p.parse_args(["list", "--file", tmp])
    assert args_list.command == "list"

    # 没有子命令应当报错退出（SystemExit 是 argparse 的正常行为）
    try:
        p.parse_args([])
        raise AssertionError("没给子命令应该报错")
    except SystemExit:
        pass

    # 端到端：add 两次 → list → sum
    assert main(["add", "12.5", "--category", "food", "--file", tmp]) == 0
    assert main(["add", "8", "--category", "transport", "--file", tmp]) == 0

    records = load_records(tmp)
    assert len(records) == 2 and records[0]["amount"] == 12.5

    assert main(["list", "--file", tmp]) == 0
    assert main(["sum", "--file", tmp]) == 0

    # 非法金额：返回 1，而不是崩掉
    assert main(["add", "-5", "--file", tmp]) == 1

    os.remove(tmp)
    print("== day18 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day18: argparse + logging' ===")
