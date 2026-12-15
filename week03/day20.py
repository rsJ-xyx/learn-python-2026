# day20.py —— W3 / D6
# 主题：综合项目 v1 —— 文件整理器（pathlib + argparse + logging + dry-run）
#
# 把 day16 的功能包装成一个真正能天天用的命令行工具：
#
#   python day20.py organize "C:\Users\alin\Downloads"          # 先看计划
#   python day20.py organize "C:\Users\alin\Downloads" --apply  # 真的执行
#   python day20.py stats "C:\Users\alin\Downloads"
#
# 要求：
#   - 默认 dry-run，要移文件必须显式加 --apply（防手滑）
#   - 日志写到文件 cleaner.log，终端只输出结果
#   - --verbose 打开 debug 日志
#
#   python day20.py --help
#   python day20.py

import argparse
import logging
from pathlib import Path

# 分类规则：改这里就能改行为，不用改代码
RULES = {
    ".jpg": "images", ".jpeg": "images", ".png": "images", ".gif": "images",
    ".txt": "docs", ".md": "docs", ".pdf": "docs", ".docx": "docs",
    ".py": "code", ".js": "code", ".html": "code", ".css": "code",
    ".zip": "archives", ".rar": "archives", ".7z": "archives",
}
DEFAULT_TARGET = "others"


# ---------------------------------------------------------------- Q1
# 写 classify(filename, rules=RULES) -> 分类目录名
#   取后缀（小写）查 rules；查不到返回 DEFAULT_TARGET
#   没有后缀（如 "README"）也返回 DEFAULT_TARGET
# TODO
def classify(filename, rules=RULES):
    raise NotImplementedError


# ---------------------------------------------------------------- Q2
# 写 plan_moves(root, rules=RULES) -> list[tuple[Path, Path]]
#   只处理 root 第一层的**文件**（跳过目录）
#   目标 = root / 分类名 / 文件名
#   目标已存在时跳过这一条（不覆盖）
#   返回 [(源路径, 目标路径), ...]
# TODO
def plan_moves(root, rules=RULES):
    raise NotImplementedError


# ---------------------------------------------------------------- Q3
# 写 apply_moves(moves, dry_run=True, logger=None) -> int
#   dry_run=True：逐条 logger.info("将移动: %s -> %s")，不真的动，返回 0
#   dry_run=False：目标目录不存在就 mkdir(parents=True, exist_ok=True)，
#                  然后 src.rename(dst)，返回成功条数
#   单条失败（如权限不足）要 catch OSError 记日志并继续，不能整个程序崩
# TODO
def apply_moves(moves, dry_run=True, logger=None):
    raise NotImplementedError


# ---------------------------------------------------------------- Q4
# 写 stats(root) -> dict[str, int]
#   统计第一层每个后缀的文件数（没有后缀记 "[no ext]"）
#   返回按数量降序的 dict
# TODO
def stats(root):
    raise NotImplementedError


# ---------------------------------------------------------------- Q5
# 写 build_parser() / main(argv=None) -> int：
#   subparser：organize <root> [--apply] / stats <root>
#   全局：-v/--verbose
#   main 里：logging.basicConfig(filename="cleaner.log", level=..., format=...)
#            然后按命令分发，返回 0 或 1
# TODO
def build_parser():
    raise NotImplementedError


def main(argv=None):
    raise NotImplementedError


# ---------------------------------------------------------------- Q6（思考题，只写注释）
# 这个工具要"每天都能用"，还差什么？
# 提示：不进 PATH 就得写完整路径；每次手动跑 vs 定时任务（Windows 任务计划程序）。
# TODO


# ================================================================ 自测
if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "a.jpg").write_text("x", encoding="utf-8")
        (root / "b.md").write_text("x", encoding="utf-8")
        (root / "c.py").write_text("x", encoding="utf-8")
        (root / "README").write_text("x", encoding="utf-8")
        (root / "folder").mkdir()
        (root / "folder" / "keep.txt").write_text("x", encoding="utf-8")

        assert classify("a.JPG") == "images", "大小写要统一"
        assert classify("README") == "others"
        assert classify("x.unknown") == "others"

        moves = plan_moves(root)
        names = {src.name for src, _ in moves}
        assert names == {"a.jpg", "b.md", "c.py", "README"}, f"计划不对: {names}"

        n = apply_moves(moves, dry_run=True)
        assert n == 0 and (root / "a.jpg").exists(), "dry_run 不能动文件"

        n = apply_moves(moves, dry_run=False)
        assert n == 4
        assert (root / "images" / "a.jpg").exists()
        assert (root / "docs" / "b.md").exists()
        assert (root / "code" / "c.py").exists()
        assert (root / "others" / "README").exists()
        assert (root / "folder" / "keep.txt").exists(), "子目录不能被处理"

        s = stats(root)
        assert s == {}, f"第一层已经没有文件了: {s}"

    print("== day20 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day20: 文件整理器 v1' ===")
