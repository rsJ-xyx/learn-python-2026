# day16.py —— W3 / D2
# 主题：pathlib 文件操作
#
# 今天的目标：把"手动在资源管理器里拖文件"变成代码。
# 用到的全是标准库，不需要装任何东西。
#
# 核心三个对象：Path（路径）、rglob（递归找）、stat（文件信息）
#
# 重要规矩：**任何会改文件的函数，都先给一个 dry_run 开关。**
# 先看它打算怎么改，确认没问题再真做。这是今天最值钱的习惯。
#
#   python day16.py


from pathlib import Path
from collections import Counter

# 测试用的临时目录会在下面的自测区里创建，这里先不写死路径。


# ---------------------------------------------------------------- Q1
# 写 list_by_suffix(root, suffix) -> list[Path]
#   找 root 下所有以 suffix 结尾的文件（递归），按文件大小从大到小排序
#   提示：Path(root).rglob(f"*{suffix}") 或 rglob("*") + path.suffix
#   stat().st_size 是字节数
def list_by_suffix(root, suffix=".py"):
    list_path = [path for path in Path(root).rglob(f"*{suffix}") if path.is_file()]
    return sorted(list_path, key=lambda x: x.stat().st_size, reverse=True)


# ---------------------------------------------------------------- Q2
# 写 count_by_suffix(root) -> dict[str, int]
#   统计每种后缀各有多少个文件（没有后缀记为 "[no ext]"），按数量从多到少返回
#   提示：Counter，然后 most_common()
def count_by_suffix(root):
    c = Counter()
    for path in Path(root).rglob("*"):
        if path.is_file():
            ext = path.suffix or "[no ext]"
            c[ext] += 1
    return dict(c.most_common())


# ---------------------------------------------------------------- Q3
# 写 plan_rename(root) -> list[tuple[Path, Path]]：**只算不改**
#   把所有文件名里的空格换成下划线；没有空格的文件不参与
#   返回 [(旧路径, 新路径), ...]，长度就是"要改几个"
def plan_rename(root):
    result = []
    root = Path(root)

    for p in root.rglob("*"):
        if not p.is_file():
            continue

        if " " in p.name:
            new_name = p.name.replace(" ", "_")
            new_path = p.with_name(new_name)
            if new_path.exists():
                continue
            result.append((p, new_path))

    return result


# ---------------------------------------------------------------- Q4
# 写 apply_rename(plan, dry_run=True) -> int
#   dry_run=True 时只打印每一条 "旧 -> 新"，返回 0
#   dry_run=False 时真的改名，返回实际改成功的个数
#   如果新路径已存在，跳过并打印提示（不覆盖）
# 提示：Path.rename()
def apply_rename(plan, dry_run=True):
    true_apply_count = 0

    if dry_run:
        for path, new_path in plan:
            print(f"{path:<8} -> {new_path:>10}")
        return 0

    else:
        for path, new_path in plan:
            if new_path.exists():
                print(f"已存在(跳过):{new_path}")
                continue
            path.rename(new_path)
            true_apply_count += 1
        return true_apply_count


# ---------------------------------------------------------------- Q5
# 写 organize(root, dry_run=True) -> int
#   把 root 第一层的文件按后缀分到子目录：.jpg/.png → images/，
#   .txt/.md/.pdf → docs/，其余 → others/
#   返回"要移动/已移动"的文件数
#   注意：只处理第一层的文件，不要动子目录里的；同名目标存在时跳过
# TODO
def organize(root, dry_run=True):
    root = Path(root)
    category_map = {
        ".jpg": "images",
        ".png": "images",
        ".txt": "docs",
        ".md": "docs",
        ".pdf": "docs",
    }
    moved = 0

    for p in list(root.iterdir()):
        if not p.is_file():
            continue

        category = category_map.get(p.suffix.lower(), "others")
        target_dir = root / category
        target = target_dir / p.name

        if target.exists():
            print(f"跳过(已存在): {target.name}")
            continue

        if dry_run:
            print(f"将移动: {p.name} -> {category}/")
            moved += 1
            continue

        target_dir.mkdir(exist_ok=True)
        p.rename(target)
        moved += 1

    return moved


# ---------------------------------------------------------------- Q6（思考题，只写注释）
# 为什么所有"批量修改文件"的功能都要先做 dry-run？举一个真实会出事的场景。
# 提示：想想"把 .py 都改成 .txt"会发生什么。
"""
把 .py 批量改成 .txt，Git 会认定“所有文件都被删了又新建”，
历史断了；更糟的是如果项目里有 setup.py、.pyi 这类依赖扩展名的文件，改完程序直接跑不起来，而且批量操作后想回滚都难。
"""



# ================================================================ 自测
if __name__ == "__main__":
    import tempfile

    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        (root / "a b.txt").write_text("x", encoding="utf-8")
        (root / "c.txt").write_text("yy", encoding="utf-8")
        (root / "big.txt").write_text("z" * 100, encoding="utf-8")
        (root / "pic.jpg").write_text("x", encoding="utf-8")
        (root / "note.md").write_text("x", encoding="utf-8")
        (root / "README").write_text("x", encoding="utf-8")
        sub = root / "sub"
        sub.mkdir()
        (sub / "inner.txt").write_text("x", encoding="utf-8")

        # Q1：递归、按大小降序
        txts = list_by_suffix(root, ".txt")
        assert [p.name for p in txts][0] == "big.txt", f"最大的应该是 big.txt: {[p.name for p in txts]}"
        assert {"a b.txt", "c.txt", "big.txt", "inner.txt"} == {p.name for p in txts}

        # Q2：按后缀计数（"README" 没有后缀 → [no ext]）
        counts = count_by_suffix(root)
        assert counts["[no ext]"] == 1
        assert counts[".txt"] == 4
        assert counts[".jpg"] == 1

        # Q3：只算不改
        plan = plan_rename(root)
        assert (root / "a b.txt") in [old for old, _ in plan]
        assert (root / "c.txt") not in [old for old, _ in plan], "没有空格的文件不该进计划"
        assert (root / "a b.txt").exists(), "plan 不允许真的改文件"

        # Q4：应用改名
        changed = apply_rename(plan, dry_run=False)
        assert changed == 1
        assert (root / "a_b.txt").exists()
        assert not (root / "a b.txt").exists()

        # Q5：先 dry-run，再真做
        n_dry = organize(root, dry_run=True)
        assert (root / "pic.jpg").exists(), "dry_run 不能真的移动"
        assert n_dry > 0

        n_real = organize(root, dry_run=False)
        assert (root / "images" / "pic.jpg").exists()
        assert (root / "docs" / "note.md").exists()
        assert (root / "others" / "README").exists()
        assert (root / "sub" / "inner.txt").exists(), "子目录里的文件不该动"

    # 冲突场景：目标已存在时两个函数都应该跳过
    with tempfile.TemporaryDirectory() as d2:
        root2 = Path(d2)
        (root2 / "a b.txt").write_text("新内容", encoding="utf-8")
        (root2 / "a_b.txt").write_text("旧内容", encoding="utf-8")

        plan2 = plan_rename(root2)
        assert plan2 == [], "目标已存在，不该进计划"

        apply_rename([(root2 / "a b.txt", root2 / "a_b.txt")], dry_run=False)
        assert (root2 / "a_b.txt").read_text(encoding="utf-8") == "旧内容", "不能覆盖"

    print("== day16 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day16: pathlib 文件操作' ===")
