import random
import time
import sys

def partition(arr, low, high, pivot_index):
    pivot_value = arr[pivot_index]

    # Move pivot to end
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    store_index = low
    for i in range(low, high):
        if arr[i] < pivot_value:
            arr[i], arr[store_index] = arr[store_index], arr[i]
            store_index += 1

    # Move pivot to its final place
    arr[store_index], arr[high] = arr[high], arr[store_index]
    return store_index


def quick_select(arr, low, high, k):
    if low == high:
        return arr[low]

    pivot_index = random.randint(low, high)
    pivot_index = partition(arr, low, high, pivot_index)

    if k == pivot_index:
        return arr[k]
    elif k < pivot_index:
        return quick_select(arr, low, pivot_index - 1, k)
    else:
        return quick_select(arr, pivot_index + 1, high, k)


# -------- Input --------
arr = [7, 10, 4, 3, 20, 15]
k = 2   # 3rd smallest element (0-based index)

# -------- Time Complexity Measurement --------
start_time = time.time()

result = quick_select(arr.copy(), 0, len(arr) - 1, k)

end_time = time.time()
execution_time = end_time - start_time

# -------- Space Complexity Measurement --------
space_array = sys.getsizeof(arr)
space_result = sys.getsizeof(result)

total_space = space_array + space_result

# -------- Output --------
print("k-th smallest element:", result)
print("Execution Time (seconds):", execution_time)
print("Estimated Space Used (bytes):", total_space)
