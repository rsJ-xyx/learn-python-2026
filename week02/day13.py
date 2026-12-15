# day13.py —— W2 / D6
# 主题：JSON 持久化 + 异常处理 + 组装
#
# 今天把这一周写的东西"变成能用的东西"：数据存到硬盘，下次打开还在。
# 这是所有真实程序的共同点——**程序会退出，数据不能丢**。
#
#   python day13.py
#
# 今天的三个新东西：
#   1. json.dump / json.load   —— 结构 ↔ 文件
#   2. try/except 的三种具体异常 —— 文件不存在、内容坏了、字段缺失
#   3. 把散落的类挪进 data_structures.py，用 import 复用


import json
import os
from data_structures import LinkedList,HashMap
CONTACTS_FILE = "contacts.json"


# ---------------------------------------------------------------- Q1
# 整理：把 day08 的 LinkedList、day10 的 HashMap 挪进一个新文件 data_structures.py，
# 然后在这里 `from data_structures import LinkedList` 试试能不能用。
#
# 注意：data_structures.py 里如果有顶层测试代码，import 时会被执行——
# 记得把它们包进 `if __name__ == "__main__":`。
#
# 这一步做完，你的仓库就有了第一个"模块"，而不是一堆脚本。
#挪了Linkedlist HashMap Stack TreeNode

# ---------------------------------------------------------------- Q2
# 通讯录的数据长这样（先用普通 list[dict]，不依赖你自己写的类）：
#   [{"name": "张三", "phone": "13800000000", "email": "z@x.com"}, ...]
#
# 写 save_contacts(contacts, path=CONTACTS_FILE)：
#   把列表写进 JSON 文件，要求中文可读（ensure_ascii=False）、缩进 2、末尾换行。
def save_contacts(contacts, path=CONTACTS_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(contacts, f, ensure_ascii=False,indent=2)
        f.write("\n")


# ---------------------------------------------------------------- Q3
# 写 load_contacts(path=CONTACTS_FILE) -> list[dict]，要能扛住三种情况：
#   ① 文件不存在        → 返回空列表 []（首次运行很正常，不算错误）
#   ② 文件内容不是合法 JSON → 打印提示，返回 []
#   ③ 读到的不是列表      → 打印提示，返回 []
#
# 提示：FileNotFoundError / json.JSONDecodeError / isinstance(data, list)
def load_contacts(path=CONTACTS_FILE):
    try:
        with open(path, "r", encoding="utf-8") as f:
            contacts = json.load(f)
            if not isinstance(contacts, list):
                print("读到的不是列表")
                return []
            return contacts
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("文件不合法")
        return []


# ---------------------------------------------------------------- Q4
# 写一个命令行通讯录，功能：
#   1 添加   2 查看全部   3 按姓名查找   4 删除   5 退出
# 要求：
#   - 每次增删后立刻存盘
#   - 输入菜单时如果输的不是数字，提示重来，不能崩
#   - 姓名重复时提示"已存在"
# TODO
def add_contact(contacts):
    name = input("请输入姓名:").strip()
    phone = input("输入电话号码:").strip()
    email = input("输入邮箱:").strip()
    if not name:
        print("姓名不为空")
        return False
    if any(c["name"] == name for c in contacts):
        print("姓名已存在")
        return False
    contacts.append({"name": name, "phone": phone, "email": email})
    return True

def show_contact(contacts):
    if not contacts:
        print("暂无联系人")
        return
    for contact in contacts:
        print(contact["name"], contact["phone"], contact["email"])

def find_contact(contacts):
    if not contacts:
        print("暂无联系人")
        return
    target_name = input("请输入联系人姓名:").strip()
    for contact in contacts:
        if contact["name"] == target_name:
            print(contact)
            return
    print("未查找到该联系人")
    return

def delete_contact(contacts):
    if not contacts:
        print("暂无联系人")
        return False
    name = input("请输入联系人姓名:").strip()
    for i,contact in enumerate(contacts):
        if contact["name"] == name:
            del contacts[i]
            return True
    else:
        print("未查找到改联系人")
        return False

def run_cli():
    contacts = load_contacts()

    while True:
        print("\n1 添加   2 查看全部  3 按姓名查找 4 删除    5 退出")
        choice = input("请选择:").strip()

        if choice == "1":
            if add_contact(contacts):
                save_contacts(contacts)
                print("已添加")
        elif choice == "2":
            show_contact(contacts)
        elif choice == "3":
            find_contact(contacts)
        elif choice == "4":
            if delete_contact(contacts):
                save_contacts(contacts)
                print("已删除")
        elif choice == "5":
            print("再见")
            break
        else:
            print("请输入1-5")


# ---------------------------------------------------------------- Q5（思考题，只写注释）
# 为什么 set 和自定义对象不能直接 json.dump？
# 提示：JSON 只认识 dict / list / str / int / float / bool / None 七种类型。
# 那自定义对象怎么办？（关键词：__dict__、dataclasses.asdict）
#JSON 只认识 7 种类型（dict/list/str/int/float/bool/null），set 和自定义对象不在其中。
#json.dump(obj.__dict__, f)          简单粗暴，但嵌套对象会崩
#dataclasses.asdict(obj)             推荐，递归处理


# ================================================================ 自测
if __name__ == "__main__":
    import tempfile

    tmp = os.path.join(tempfile.gettempdir(), "test_contacts.json")
    if os.path.exists(tmp):
        os.remove(tmp)

    # ① 文件不存在 → 空列表
    assert load_contacts(tmp) == []

    # ② 正常存取
    data = [{"name": "张三", "phone": "138", "email": "z@x.com"}]
    save_contacts(data, tmp)
    assert load_contacts(tmp) == data

    # ③ 中文没被转义
    with open(tmp, encoding="utf-8") as f:
        assert "张三" in f.read(), "ensure_ascii=False 没加"

    # ④ 文件坏了 → 不崩，返回 []
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("{这不是合法 JSON")
    assert load_contacts(tmp) == []

    # ⑤ 内容不是列表 → 返回 []
    with open(tmp, "w", encoding="utf-8") as f:
        f.write('{"name": "张三"}')
    assert load_contacts(tmp) == []

    os.remove(tmp)
    print("== day13 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day13: JSON 持久化与通讯录' ===")


