import time
import random
import sys

# -----------------------------
# INSERTION SORT
# -----------------------------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key


# -----------------------------
# MERGE SORT
# -----------------------------
def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


# -----------------------------
# QUICK SORT (Lomuto Partition)
# -----------------------------
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


# -----------------------------
# TIME MEASUREMENT
# -----------------------------
def measure_time(sort_func, arr, is_quick=False):
    copy_arr = arr.copy()

    start = time.perf_counter()

    if is_quick:
        sort_func(copy_arr, 0, len(copy_arr) - 1)
    else:
        result = sort_func(copy_arr)
        if result is not None:
            copy_arr = result

    end = time.perf_counter()

    return (end - start) * 1000  # milliseconds


# -----------------------------
# DATASET GENERATOR
# -----------------------------
def generate_datasets(size):
    random.seed(42)

    random_list = [random.randint(1, 100000) for _ in range(size)]
    sorted_list = list(range(size))
    reverse_list = list(range(size, 0, -1))

    return random_list, sorted_list, reverse_list


# -----------------------------
# CORRECTNESS CHECK
# -----------------------------
def correctness_check():
    test = [5, 2, 9, 1, 5, 6]
    expected = sorted(test)

    a = test.copy()
    insertion_sort(a)

    b = merge_sort(test.copy())

    c = test.copy()
    quick_sort(c, 0, len(c) - 1)

    print("Correctness Check:")
    print("Insertion:", a)
    print("Merge    :", b)
    print("Quick    :", c)
    print("Expected :", expected)
    print()


# -----------------------------
# MAIN EXPERIMENT
# -----------------------------
def run_experiments():
    sizes = [1000, 5000, 10000]

    with open("output.txt", "w") as f:

        for size in sizes:
            random_list, sorted_list, reverse_list = generate_datasets(size)

            datasets = [
                ("Random", random_list),
                ("Sorted", sorted_list),
                ("Reverse", reverse_list),
            ]

            for name, data in datasets:
                ins_time = measure_time(insertion_sort, data)
                mer_time = measure_time(merge_sort, data)
                qui_time = measure_time(quick_sort, data, True)

                result = f"Size={size}, Type={name} | Insertion={ins_time:.3f} ms | Merge={mer_time:.3f} ms | Quick={qui_time:.3f} ms\n"

                print(result)
                f.write(result)


# -----------------------------
# ENTRY POINT
# -----------------------------
if __name__ == "__main__":
    sys.setrecursionlimit(20000)

    correctness_check()
    run_experiments()