import random
import numpy as np
import time


random.seed(42)
np.random.seed(42)

increasing_whole = list(range(1, 1000001))

decreasing_whole = list(range(1000000, 0, -1))

random_whole_1 = [random.randint(1, 1000000) for _ in range(1000000)]
random_whole_2 = [random.randint(1, 1000000) for _ in range(1000000)]
random_whole_3 = [random.randint(1, 1000000) for _ in range(1000000)]
random_whole_4 = [random.randint(1, 1000000) for _ in range(1000000)]

random_real_1 = [random.uniform(1, 1000000) for _ in range(1000000)]
random_real_2 = [random.uniform(1, 1000000) for _ in range(1000000)]
random_real_3 = [random.uniform(1, 1000000) for _ in range(1000000)]
random_real_4 = [random.uniform(1, 1000000) for _ in range(1000000)]


def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)



def heapsort(arr):
    def heapify(arr, n, i):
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
    n = len(arr)
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    # Extract elements from heap
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    return arr


def mergesort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = mergesort(arr[:mid])
    right = mergesort(arr[mid:])
    return merge(left, right)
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


test_cases = {
    "increasing_whole": increasing_whole,
    "decreasing_whole": decreasing_whole,
    "random_whole_1": random_whole_1,
    "random_whole_2": random_whole_2,
    "random_whole_3": random_whole_3,
    "random_whole_4": random_whole_4,
    "random_real_1": random_real_1,
    "random_real_2": random_real_2,
    "random_real_3": random_real_3,
    "random_real_4": random_real_4,
}


for test_name, test_data in test_cases.items():
    print(f"\n{test_name} (length: {len(test_data)})")
    print("-" * 60)
    
    # Numpy sort
    data_copy = test_data.copy()
    start = time.time()
    np.sort(data_copy)
    numpy_time = time.time() - start
    print(f"Numpy sort:       {numpy_time:.6f} seconds")
    
    # Quicksort
    data_copy = test_data.copy()
    start = time.time()
    quicksort(data_copy)
    quicksort_time = time.time() - start
    print(f"Quicksort:        {quicksort_time:.6f} seconds")
    
    # Heapsort
    data_copy = test_data.copy()
    start = time.time()
    heapsort(data_copy)
    heapsort_time = time.time() - start
    print(f"Heapsort:         {heapsort_time:.6f} seconds")
    
    # Mergesort
    data_copy = test_data.copy()
    start = time.time()
    mergesort(data_copy)
    mergesort_time = time.time() - start
    print(f"Mergesort:        {mergesort_time:.6f} seconds")
