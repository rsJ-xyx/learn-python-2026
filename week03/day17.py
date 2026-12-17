# day17.py —— W3 / D3
# 主题：datetime + JSON —— 记账本的数据层
#
# 一个"数据层"只做三件事：读进来、算清楚、写回去。
# 今天不写界面、不写命令行——先把数据算对。
#
# 记账记录长这样：
#   {"date": "2026-12-01", "amount": 12.5, "category": "food", "note": "午饭"}
#
#   python day17.py


import json
from datetime import date

# ---------------------------------------------------------------- Q1
# 写 parse_date(s) -> date：把 "2026-12-01" 转成 date 对象
#   date.fromisoformat("2026-12-01")
# 非法格式要抛 ValueError（fromisoformat 本来就会抛，别吞掉）
# TODO
def parse_date(s):
    return date.fromisoformat(s)


# ---------------------------------------------------------------- Q2
# 写 days_between(a, b) -> int：两个日期字符串相差几天（b - a）
#   "2026-12-01" 到 "2026-12-10" → 9
#   提示：两个 date 相减得到 timedelta，.days 取天数
def days_between(a, b):
    date_a = parse_date(a)
    date_b = parse_date(b)
    time_delta = (date_b - date_a).days
    return time_delta


# ---------------------------------------------------------------- Q3
# 写 month_key(date_str) -> "2026-12"：从日期字符串取出年月
# 提示：date[0:7] 或者 parse_date(s).strftime("%Y-%m")
def month_key(date_str):
    return parse_date(date_str).strftime("%Y-%m")


# ---------------------------------------------------------------- Q4
# 写 add_record(records, date_str, amount, category, note="") -> dict
#   校验：日期必须是合法的 YYYY-MM-DD；amount 必须 > 0（否则 ValueError）
#   把记录 append 进 records，并返回这条记录
#   提示：先 parse_date 校验，再 round(amount, 2)
def add_record(records, date_str, amount, category, note=""):
    if amount <= 0:
        raise ValueError("金额必须大于零")
    d = parse_date(date_str)
    record = dict(date=date_str, amount=round(amount,2), category=category, note=note)
    records.append(record)
    return record

# ---------------------------------------------------------------- Q5
# 写 summarize_by_month(records) -> dict[str, float]
#   把金额按 "YYYY-MM" 累加，返回 {"2026-12": 30.5, "2026-11": 8.0}
# 写 summarize_by_category(records) -> dict[str, float]
#   按分类累加
# 提示：两个都可以用 dict.get(k, 0) + v 的累加模式
def summarize_by_month(records):
    summary = {}
    for record in records:
        key = month_key(record["date"])
        summary[key] = summary.get(key,0) + record["amount"]
    return summary

def summarize_by_category(records):
    summary = {}
    for record in records:
        key = record["category"]
        summary[key] = summary.get(key,0) + record["amount"]
    return summary


# ---------------------------------------------------------------- Q6
# 写 save_records(records, path) / load_records(path) -> list[dict]
#   save：ensure_ascii=False、indent=2、末尾换行
#   load：文件不存在返回 []；内容不合法（JSON 坏了 / 不是列表）打印提示并返回 []
#   注意：这里的“内容不合法”和 day13 一样，不要在 except 里返回未赋值的变量。
def save_records(records, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write(json.dumps(records, ensure_ascii=False,indent=2))
        f.write("\n")
    return


def load_records(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                contents = json.loads(f.read())
        except json.JSONDecodeError:
            print("内容不合法")
            return []
        except FileNotFoundError:
            print("文件不存在")
            return []
        if not isinstance(contents, list):
            print("不是列表")
            return []
        return contents


# ================================================================ 自测
if __name__ == "__main__":
    import tempfile, os

    assert parse_date("2026-12-01") == date(2026, 12, 1)
    assert days_between("2026-12-01", "2026-12-10") == 9
    assert month_key("2026-12-01") == "2026-12"

    try:
        parse_date("2026/12/01")
        raise AssertionError("斜杠格式应该失败")
    except ValueError:
        pass

    records = []
    add_record(records, "2026-12-01", 12.5, "food", "午饭")
    add_record(records, "2026-12-02", 8.0, "food")
    add_record(records, "2026-11-30", 20.0, "transport")
    assert len(records) == 3
    assert records[0]["note"] == "午饭"

    try:
        add_record(records, "2026-12-03", -5, "food")
        raise AssertionError("负数金额应被拒绝")
    except ValueError:
        pass
    try:
        add_record(records, "不是日期", 1, "food")
        raise AssertionError("非法日期应被拒绝")
    except ValueError:
        pass

    assert summarize_by_month(records) == {"2026-12": 20.5, "2026-11": 20.0}
    assert summarize_by_category(records) == {"food": 20.5, "transport": 20.0}

    tmp = os.path.join(tempfile.gettempdir(), "test_ledger_records.json")
    if os.path.exists(tmp):
        os.remove(tmp)
    assert load_records(tmp) == []
    save_records(records, tmp)
    assert load_records(tmp) == records
    with open(tmp, encoding="utf-8") as f:
        assert "午饭" in f.read(), "ensure_ascii=False 没加"
    os.remove(tmp)
    # 非 JSON 内容：JSON 坏了 → 返回 []
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("{这不是合法 JSON")
    assert load_records(tmp) == []

    # 是 JSON，但不是列表 → 返回 []
    with open(tmp, "w", encoding="utf-8") as f:
        f.write('{"name": "张三"}')
    assert load_records(tmp) == []
    os.remove(tmp)

    # 非补零日期：要么拒绝，要么规范化
    try:
        add_record([], "2026-1-1", 5, "food")
        raise AssertionError("这里不该接受")
    except ValueError:
        pass

    print("== day17 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day17: 记账本数据层' ===")
