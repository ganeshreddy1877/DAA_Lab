#!/usr/bin/env python3
"""
sorting_benchmark.py

A complete, working benchmark of 11 sorting algorithms.
Includes correction for Radix Sort (negatives) and Bucket Sort logic.
"""

import random
import time
import math
import sys
from typing import List, Callable, Tuple, Any

# Increase recursion depth for deep recursion in QuickSort/MergeSort on large arrays
sys.setrecursionlimit(5000)

# ==========================================
# 1. O(n^2) Simple Sorting Algorithms
# ==========================================

def bubble_sort(arr: List[int]) -> List[int]:
    """Standard Bubble Sort."""
    a = arr[:]
    n = len(a)
    for i in range(n):
        for j in range(0, n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def optimized_bubble_sort(arr: List[int]) -> List[int]:
    """Bubble Sort with early exit flag."""
    a = arr[:]
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - 1 - i):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a

def selection_sort(arr: List[int]) -> List[int]:
    """Selection Sort."""
    a = arr[:]
    n = len(a)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
    return a

def insertion_sort(arr: List[int]) -> List[int]:
    """Insertion Sort."""
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def shell_sort(arr: List[int]) -> List[int]:
    """Shell Sort using n//2 gap sequence."""
    a = arr[:]
    n = len(a)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = a[i]
            j = i
            while j >= gap and a[j - gap] > temp:
                a[j] = a[j - gap]
                j -= gap
            a[j] = temp
        gap //= 2
    return a

# ==========================================
# 2. O(n log n) Efficient Sorting Algorithms
# ==========================================

def merge_sort(arr: List[int]) -> List[int]:
    """Merge Sort (Recursive)."""
    if len(arr) <= 1:
        return arr[:]
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return _merge(left, right)

def _merge(left: List[int], right: List[int]) -> List[int]:
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

def quick_sort(arr: List[int]) -> List[int]:
    """Quick Sort (Recursive, Random Pivot)."""
    a = arr[:]
    _quick_sort_inplace(a, 0, len(a) - 1)
    return a

def _quick_sort_inplace(a: List[int], lo: int, hi: int) -> None:
    if lo >= hi:
        return
    # Random pivot to avoid worst-case on sorted data
    pivot_idx = random.randint(lo, hi)
    a[lo], a[pivot_idx] = a[pivot_idx], a[lo]
    
    pivot = a[lo]
    i = lo + 1
    for j in range(lo + 1, hi + 1):
        if a[j] < pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[lo], a[i - 1] = a[i - 1], a[lo]
    
    _quick_sort_inplace(a, lo, i - 2)
    _quick_sort_inplace(a, i, hi)

def heap_sort(arr: List[int]) -> List[int]:
    """Heap Sort."""
    a = arr[:]
    n = len(a)
    
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        _heapify(a, n, i)
        
    # Extract elements
    for i in range(n - 1, 0, -1):
        a[i], a[0] = a[0], a[i]
        _heapify(a, i, 0)
    return a

def _heapify(arr: List[int], n: int, i: int) -> None:
    largest = i
    l = 2 * i + 1
    r = 2 * i + 2
    
    if l < n and arr[l] > arr[largest]:
        largest = l
    if r < n and arr[r] > arr[largest]:
        largest = r
        
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        _heapify(arr, n, largest)

def python_timsort(arr: List[int]) -> List[int]:
    """Python's Built-in Sorted (Timsort)."""
    return sorted(arr)

# ==========================================
# 3. Distribution Sorting Algorithms
# ==========================================

def counting_sort(arr: List[int]) -> List[int]:
    """Counting Sort (Handles negatives)."""
    if not arr: return []
    a = arr[:]
    min_val = min(a)
    max_val = max(a)
    range_val = max_val - min_val + 1
    
    count = [0] * range_val
    output = [0] * len(a)
    
    for i in range(len(a)):
        count[a[i] - min_val] += 1
        
    for i in range(1, len(count)):
        count[i] += count[i-1]
        
    for i in range(len(a) - 1, -1, -1):
        output[count[a[i] - min_val] - 1] = a[i]
        count[a[i] - min_val] -= 1
        
    return output

def radix_sort_lsd(arr: List[int]) -> List[int]:
    """Radix Sort (LSD) - Handles negatives properly."""
    if not arr: return []
    
    negatives = [-x for x in arr if x < 0]
    non_negatives = [x for x in arr if x >= 0]
    
    def _radix_core(nums):
        if not nums: return []
        max_val = max(nums)
        exp = 1
        while max_val // exp > 0:
            buckets = [[] for _ in range(10)]
            for num in nums:
                digit = (num // exp) % 10
                buckets[digit].append(num)
            nums = []
            for bucket in buckets:
                nums.extend(bucket)
            exp *= 10
        return nums

    sorted_non_neg = _radix_core(non_negatives)
    sorted_neg = _radix_core(negatives)
    
    # Reverse negatives to restore correct order (e.g. -5 comes before -1)
    return [-x for x in sorted_neg[::-1]] + sorted_non_neg

def bucket_sort(arr: List[int]) -> List[int]:
    """Bucket Sort (Generic for Ints/Floats)."""
    if not arr: return []
    a = arr[:]
    
    min_val = min(a)
    max_val = max(a)
    count = len(a)
    
    if min_val == max_val:
        return a

    # Create buckets
    # Use sqrt(n) or simple 10 buckets. Using 10 here for simplicity.
    bucket_count = 10
    buckets = [[] for _ in range(bucket_count)]
    
    for num in a:
        # Normalize to 0..1 range then map to bucket index
        idx = int(((num - min_val) / (max_val - min_val)) * (bucket_count - 1))
        buckets[idx].append(num)
    
    # Sort individual buckets and concatenate
    sorted_arr = []
    for bucket in buckets:
        sorted_arr.extend(sorted(bucket)) # Using Timsort for the small buckets
        
    return sorted_arr

# ==========================================
# 4. Benchmarking Infrastructure
# ==========================================

def run_benchmark(name: str, sort_func: Callable, data: List[int], expected: List[int]):
    # Pass a COPY of the data so the original list isn't modified for the next algorithm
    data_copy = data[:]
    
    start = time.perf_counter()
    try:
        result = sort_func(data_copy)
    except RecursionError:
        print(f"| {name:<25} | {'ERROR: Recursion Limit':<20} | {'FAIL':<8} |")
        return None

    end = time.perf_counter()
    runtime = end - start
    
    is_correct = (result == expected)
    status = "PASS" if is_correct else "FAIL"
    
    print(f"| {name:<25} | {runtime:15.6f} s | {status:<8} |")
    return (name, runtime)

if __name__ == "__main__":
    # --- Configuration ---
    ARRAY_SIZE = 5000     # Adjust this: 1000 for fast test, 5000 for good benchmark
    MAX_VALUE = 10000     # Range of numbers (-10000 to 10000)
    
    print(f"Generating {ARRAY_SIZE} random integers (range +/- {MAX_VALUE})...")
    test_data = [random.randint(-MAX_VALUE, MAX_VALUE) for _ in range(ARRAY_SIZE)]
    
    # Get the "Ground Truth" using Python's reliable sorted()
    expected_result = sorted(test_data)
    
    algorithms = [
        ("Bubble Sort", bubble_sort),
        ("Optimized Bubble", optimized_bubble_sort),
        ("Selection Sort", selection_sort),
        ("Insertion Sort", insertion_sort),
        ("Shell Sort", shell_sort),
        ("Merge Sort", merge_sort),
        ("Quick Sort", quick_sort),
        ("Heap Sort", heap_sort),
        ("Counting Sort", counting_sort),
        ("Radix Sort (LSD)", radix_sort_lsd),
        ("Bucket Sort", bucket_sort),
        ("Python Built-in", python_timsort),
    ]

    print("\n" + "="*56)
    print(f"| {'Algorithm':<25} | {'Time':<17} | {'Status':<8} |")
    print("="*56)

    results = []
    
    for name, func in algorithms:
        res = run_benchmark(name, func, test_data, expected_result)
        if res:
            results.append(res)
            
    print("="*56)
    
    # Print Ranked Summary
    results.sort(key=lambda x: x[1])
    print("\n🏆 FASTEST TO SLOWEST:")
    for i, (name, runtime) in enumerate(results):
        print(f"{i+1}. {name:<20} : {runtime:.6f} s")