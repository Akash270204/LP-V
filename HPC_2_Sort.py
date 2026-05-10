import random
import time
from multiprocessing import Pool

# ---------- Bubble Sort ----------

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def compare(pair):
    a, b = pair
    if a > b:
        return (b, a)
    return (a, b)

def parallel_bubble_sort(arr):
    n = len(arr)
    with Pool() as p:
        for i in range(n):
            start = i % 2
            pairs = []
            for j in range(start, n - 1, 2):
                pairs.append((arr[j], arr[j + 1]))
            result = p.map(compare, pairs)
            index = 0
            for j in range(start, n - 1, 2):
                arr[j], arr[j + 1] = result[index]
                index += 1
    return arr

# ---------- Merge Sort ----------

def merge(left, right):
    result = []
    while left and right:
        if left[0] < right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))
    result.extend(left)
    result.extend(right)
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def parallel_merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    with Pool(2) as p:
        left, right = p.map(merge_sort, [arr[:mid], arr[mid:]])
    return merge(left, right)

# ---------- Main ----------

if __name__ == "__main__":
    arr = [random.randint(1, 100) for _ in range(10)]
    print("Original Array :", arr)

    print("\nBubble Sort")
    t = time.time()
    print("Sequential :", bubble_sort(arr.copy()))
    print("Time :", time.time() - t) 

    t = time.time()
    print("Parallel   :", parallel_bubble_sort(arr.copy()))
    print("Time :", time.time() - t)

    print("\nMerge Sort")
    t = time.time()
    print("Sequential :", merge_sort(arr.copy()))
    print("Time :", time.time() - t)

    t = time.time()
    print("Parallel   :", parallel_merge_sort(arr.copy()))
    print("Time :", time.time() - t)