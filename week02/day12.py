# day12.py —— W2 / D5
# 主题：三种排序 + 复杂度实测
#
# 排序是"复杂度"这个概念最直观的地方。今天不背结论，
# 用 time.perf_counter() 亲手测一次——你会看到 O(n²) 和 O(n log n)
# 在 10000 个数据上差多少倍，那个数字比任何教科书都记得牢。
#
#   python day12.py
from time import perf_counter
import random
# ---------------------------------------------------------------- Q1
# 插入排序：把每个元素插到前面已排好的序列里正确的位置。
# 平均 O(n²)，但**几乎有序的数组很快**（接近 O(n)）。
def insertion_sort(nums):
    if len(nums)<=1:
        return nums
    for i in range(1, len(nums)):
        key = nums[i]
        j = i-1
        while j>=0 and nums[j]>key:
            nums[j+1] = nums[j]
            j -= 1
        nums[j+1] = key
    return nums

# ---------------------------------------------------------------- Q2
# 归并排序：分成两半，各自排好，再合并。
# 严格 O(n log n)，**稳定**，但需要 O(n) 额外空间。
# 提示：写一个 merge(left, right) 辅助函数，别一个函数塞完。
def merge(left, right,key):
    result = []
    i=j=0
    while i<len(left) and j<len(right):
        if key(left[i])<=key(right[j]):
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(nums,key = None):
    if key is None:
        key = lambda x: x

    if len(nums)<=1:
        return nums

    mid = len(nums)//2
    left = merge_sort(nums[:mid],key)
    right = merge_sort(nums[mid:],key)
    return merge(left, right,key)


# ---------------------------------------------------------------- Q3
# 快速排序：选一个基准（pivot），比它小的放左边，大的放右边，再递归。
# 平均 O(n log n)，最坏 O(n²)，**不稳定**，原地排序。
def quick_sort(nums):
    if len(nums)<=1:
        return nums
    pivot = nums[0]
    left = [x for x in nums if x < pivot]
    mid = [x for x in nums if x == pivot]
    right = [x for x in nums if x > pivot]
    return quick_sort(left) + mid + quick_sort(right)

# ---------------------------------------------------------------- Q4
# 写一个计时函数，比较三种排序在 n = 1000 / 3000 时的耗时（毫秒）。
#   from time import perf_counter
# 随机数据用 random.sample(range(n*10), n) 生成，保证不重复。
#
# 注意：测之前先复制一份数据（nums.copy()），否则第一个排序会把数据排好，
#       后面的排序就在"已有序"的输入上跑，结果全是假的。
def time_spend():
    for n in [1000,2000]:
        data_ = random.sample(range(n*10), n)
        start = perf_counter()
        insertion_sort(data_.copy())
        end = perf_counter()
        print(f"插入排序耗时:{end-start:.6f}")
        start = perf_counter()
        merge_sort(data_.copy())
        end = perf_counter()
        print(f"归并排序耗时:{end - start:.6f}")
        start = perf_counter()
        quick_sort(data_.copy())
        end = perf_counter()
        print(f"快速排序耗时:{end - start:.6f}")

# ---------------------------------------------------------------- Q5
# 稳定性实验：
#   data = [("a", 2), ("b", 1), ("c", 2), ("d", 1)]
# 按第二个元素排序，观察相同值 ("a",2) 和 ("c",2) 的相对顺序是否保持。
# 用 sorted(data, key=lambda x: x[1]) 和自己写的归并排序各试一次。
# 结论写在注释里：稳定 = 相同 key 的元素保持原来的相对顺序。
def stability_experiment():
    data = [("a", 2), ("b", 1), ("c", 2), ("d", 1)]
    print(f"python自带排序 ",sorted(data.copy(), key=lambda x: x[1]))
    print(f"归并排序 ",merge_sort(data.copy(),key=lambda x: x[1]))


# ---------------------------------------------------------------- Q6
# 最坏情况实验：给 quick_sort 一个**已经排好序**的数组（长度为 1000），
# 看它是不是明显变慢，并解释为什么。
# 提示：如果每次都取第一个元素当 pivot，有序数组会让递归变斜，退化成 O(n²)。
# 结论写注释，不用改代码。
def the_worst_case():
    data1 = [x for x in range(500)]
    data2 = random.sample(range(1000), 500)
    start = perf_counter()
    quick_sort(data1)
    end = perf_counter()
    print(f"有序排序时间:{end-start:.6f}")
    start = perf_counter()
    quick_sort(data2)
    end = perf_counter()
    print(f"无序排序时间:{end-start:.6f}")

# ---------------------------------------------------------------- Q7（思考题，只写注释）
# Python 内置的 sorted() 用的是 Timsort：
#   - O(n log n)，且**稳定**
#   - 对"部分有序"的数据特别快，接近 O(n)
# 所以生产代码永远用 sorted()，手写排序只是为了理解原理。
# 写两行：什么场景你会真的自己写排序？
#数据大于内存	要外部排序：分块排序 + 归并落盘
#自定义顺序约束	比如“拓扑排序”“按依赖关系排”
#极端性能敏感	已确认排序是瓶颈，且能利用数据特征（如基数排序）
#分布式	多机排序后归并


# ================================================================ 自测
if __name__ == "__main__":
    random.seed(42)

    for n in (0, 1, 5, 50):
        data = random.sample(range(1000), n)
        expect = sorted(data)
        assert insertion_sort(data.copy()) == expect, f"插入排序 n={n}"
        assert merge_sort(data.copy()) == expect, f"归并排序 n={n}"
        assert quick_sort(data.copy()) == expect, f"快速排序 n={n}"

    assert insertion_sort([3, 3, 1, 1, 2]) == [1, 1, 2, 3, 3], "有重复元素时要能处理"
    assert merge_sort([]) == []

    time_spend()
    stability_experiment()
    the_worst_case()
    print("== day12 全部通过 ==")
    print("=== 收工：git add . && git commit -m 'day12: 三种排序' ===")


