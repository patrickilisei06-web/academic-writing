import random
import time
import re

# -------------------------
# Sorting Algorithms
# -------------------------

open("generated_lists.txt", "w").close()


def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
    return arr


def selection_sort(arr):
    arr = arr.copy()
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr)//2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def quick_sort(arr):
    arr = arr.copy()
    stack = [(0, len(arr) - 1)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        # randomized pivot
        p = random.randint(lo, hi)
        arr[p], arr[hi] = arr[hi], arr[p]
        pivot = arr[hi]
        # Lomuto partition
        i = lo - 1
        for j in range(lo, hi):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i+1], arr[hi] = arr[hi], arr[i+1]
        # push the larger partition first so the smaller is processed sooner
        if (i - lo) > (hi - (i + 2)):
            stack.append((lo, i))
            stack.append((i + 2, hi))
        else:
            stack.append((i + 2, hi))
            stack.append((lo, i))
    return arr


# ---------------------------
# Function to save the lists 
# ---------------------------

def save_list_to_file(size, data_type, data, sorted_data):
    filename = "generated_lists.txt"

    with open(filename, "a") as f:
        f.write(f"\nLIST SIZE: {size}\n")
        f.write(f"DATA TYPE: {data_type}\n")
        f.write("INPUT:\n")
        f.write(str(data))
        f.write("\n\nSORTED:\n")
        f.write(str(sorted_data))
        f.write("\n" + "-"*50 + "\n")


# -------------------------
# Data Generators
# -------------------------

_shakespeare_cache = []

def shakespeare_words(n):
    # cache the corpus once instead of re-reading the file every call
    if not _shakespeare_cache:
        try:
            with open("t8.shakespeare.txt", "r", encoding="utf-8") as f:
                text = f.read()
            _shakespeare_cache.extend(re.findall(r"[a-zA-Z]+", text.lower()))
        except FileNotFoundError:
            print("(t8.shakespeare.txt not found - Shakespeare generator returns empty)")
            return []
    # random sample so each rep gets a different list of words
    return random.choices(_shakespeare_cache, k=n)


def random_float_list(n):
    return [random.uniform(0, 100000) for _ in range(n)]


def random_char_list(n):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return [random.choice(letters) for _ in range(n)]


def random_string_list(n, length=10):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return [''.join(random.choice(letters) for _ in range(length)) for _ in range(n)]


def random_list(n):
    return [random.randint(0, 100000) for _ in range(n)]


def sorted_list(n):
    return list(range(n))


def reverse_sorted_list(n):
    return list(range(n, 0, -1))


def almost_sorted_list(n):
    arr = list(range(n))
    if n < 2:
        return arr
    swaps = max(1, int(n * 0.02))
    for _ in range(swaps):
        i = random.randint(0, n - 2)
        # swap ADJACENT elements only - keeps the list nearly sorted with
        # few inversions. Random faraway swaps would create catastrophic
        # disorder and the data wouldn't really be "almost sorted".
        arr[i], arr[i+1] = arr[i+1], arr[i]
    return arr


def flat_list(n):
    values = [1, 2, 3, 4, 5]
    return [random.choice(values) for _ in range(n)]


# -------------------------
# Test Function
# -------------------------

def test_sort(sort_function, data):
    start = time.perf_counter()
    sort_function(data)
    end = time.perf_counter()
    return end - start


# -------------------------
# Experiment Setup
# -------------------------

sizes = [20, 50, 100, 1000, 5000]

data_generators = {
    "Shakespeare": shakespeare_words,
    "Float": random_float_list,
    "Char": random_char_list,
    "String": random_string_list,
    "Random": random_list,
    "Sorted": sorted_list,
    "Reverse": reverse_sorted_list,
    "Almost Sorted": almost_sorted_list,
    "Flat": flat_list
}

sorting_algorithms = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Selection Sort": selection_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort
}

repetitions = {
    20: 10000,
    50: 5000,
    100: 2000,
    1000: 200,
    5000: 50
}


# -------------------------
# Run Experiments
# -------------------------

for size in sizes:

    print("\n===============================")
    print("LIST SIZE:", size)
    print("===============================")

    for data_name, generator in data_generators.items():

        print("\nData Type:", data_name)

        reps = repetitions[size]

        # Pre-generate FRESH data for each repetition. All 5 algorithms in
        # this round will sort the same `reps` samples, which gives a fair
        # head-to-head comparison. Across reps, the data changes - so we're
        # actually averaging over many samples instead of sorting one list
        # 2000 times.
        all_data = [generator(size) for _ in range(reps)]

        # Save one input + its sorted output to the .txt for transparency
        if size <= 100000000000000:
            save_list_to_file(size, data_name, all_data[0], sorted(all_data[0]))

        for sort_name, sort_func in sorting_algorithms.items():

            total_time = 0

            for r in range(reps):
                total_time += test_sort(sort_func, all_data[r])

            avg_time = total_time / reps

            print(f"{sort_name:15s} -> {avg_time:.6f} seconds")