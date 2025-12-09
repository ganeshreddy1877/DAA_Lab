import random
import time
from typing import List

def generate_random_array(size: int, max_val: int) -> List[int]:
    return [random.randint(1, max_val) for _ in range(size)]

def bubble_sort(arr: List[int]) -> List[int]:
    arr = arr[:]
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

def insertion_sort(arr: List[int]) -> List[int]:
    arr = arr[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        
        arr[j + 1] = key
    return arr

def heapify(arr: List[int], n: int, i: int) -> None:
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)

def heap_sort(arr: List[int]) -> List[int]:
    arr = arr[:]
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)

    return arr

def bucket_sort(arr: List[int]) -> List[int]:
    if len(arr) == 0:
        return arr

    arr = arr[:]
    
    bucket_count = 10 
    
    max_value = max(arr) if max(arr) > 0 else 1 

    buckets = [[] for _ in range(bucket_count)]

    for num in arr:
        index = int((num / max_value) * (bucket_count - 1))
        index = min(index, bucket_count - 1)
        buckets[index].append(num)

    for b in buckets:
        b.sort()

    sorted_arr = []
    for b in buckets:
        sorted_arr.extend(b)
        
    return sorted_arr

if __name__ == "__main__":
    
    # --- Configuration Updated for 5000 elements for proper benchmarking ---
    ARRAY_SIZE = 5000 
    MAX_VALUE = 10000
    
    test_array = generate_random_array(ARRAY_SIZE, MAX_VALUE)
    
    print(f"--- Sorting Algorithm Performance Comparison ({ARRAY_SIZE} Elements) ---")
    
    # --- Bubble Sort ---
    start_time = time.time()
    bubble_sort(test_array)
    end_time = time.time()
    print(f"1. Bubble Sort Time: \t\t{end_time - start_time:.6f} seconds")

    # --- Insertion Sort ---
    start_time = time.time()
    insertion_sort(test_array)
    end_time = time.time()
    print(f"2. Insertion Sort Time: \t{end_time - start_time:.6f} seconds")

    # --- Heap Sort ---
    start_time = time.time()
    heap_sort(test_array)
    end_time = time.time()
    print(f"3. Heap Sort Time: \t\t{end_time - start_time:.6f} seconds")

    # --- Bucket Sort ---
    start_time = time.time()
    bucket_sort(test_array)
    end_time = time.time()
    print(f"4. Bucket Sort Time: \t\t{end_time - start_time:.6f} seconds")

    # --- Python Built-in Sort ---
    start_time = time.time()
    sorted(test_array)
    end_time = time.time()
    print(f"5. Python Built-in Sort Time: \t{end_time - start_time:.6f} seconds")
    
    print("\nNote: Output array is suppressed due to large size.")