import random
import numpy as np
import time
import csv
import json
import os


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

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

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


def _time_function(fn, data):
    start = time.perf_counter()
    fn(data)
    return time.perf_counter() - start


def _np_sort_time(data):
    start = time.perf_counter()
    np.sort(np.array(data))
    return time.perf_counter() - start


def run_and_save_bench(results_path='benchmark_results.json', max_n=20000):
    datasets = {
        'increasing_whole': increasing_whole,
        'decreasing_whole': decreasing_whole,
        'random_whole_1': random_whole_1,
        'random_whole_2': random_whole_2,
        'random_whole_3': random_whole_3,
        'random_whole_4': random_whole_4,
        'random_real_1': random_real_1,
        'random_real_2': random_real_2,
        'random_real_3': random_real_3,
        'random_real_4': random_real_4,
    }

    algos = {
        'numpy': _np_sort_time,
        'quicksort': lambda d: _time_function(quicksort, d[:]),
        'heapsort': lambda d: _time_function(lambda a: heapsort(a[:]), d[:]),
        'mergesort': lambda d: _time_function(mergesort, d[:]),
    }

    results = {}
    print("Running benchmarks (sliced to at most {} items)...".format(max_n))
    for name, arr in datasets.items():
        n = min(len(arr), max_n)
        sample = arr[:n]
        print(f"\nDataset: {name} (n={n})")
        results[name] = {}
        for algo_name, func in algos.items():
            try:
                t = func(sample)
            except Exception as e:
                t = None
                print(f"{algo_name}: error: {e}")
            results[name][algo_name] = t
            print(f"{algo_name:10s}: {t if t is None else f'{t:.6f} s'}")

    with open(results_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\nSaved benchmark results to {results_path}")

    
    csv_path = os.path.splitext(results_path)[0] + '.csv'
    with open(csv_path, 'w', newline='') as cf:
        writer = csv.writer(cf)
        header = ['dataset', 'quicksort', 'heapsort', 'mergesort', 'numpysort']
        writer.writerow(header)
        for ds, algs in results.items():
            row = [ds]
            # map column names to keys in results (numpysort uses key 'numpy')
            for col in ['quicksort', 'heapsort', 'mergesort', 'numpysort']:
                if col == 'numpysort':
                    t = algs.get('numpy')
                else:
                    t = algs.get(col)
                row.append('' if t is None else f"{t:.6f}")
            writer.writerow(row)
    print(f"Saved CSV results to {csv_path}")
    return results


def plot_results_from_dict(results, out_png='sort_runtimes.png'):
    try:
        import matplotlib.pyplot as plt
        import numpy as _np
    except ModuleNotFoundError:
        print("matplotlib is required to produce the plot. Install with:\n  python -m pip install matplotlib")
        return

    datasets = list(results.keys())
    algos = list(next(iter(results.values())).keys())
    n_ds = len(datasets)
    n_alg = len(algos)

    x = _np.arange(n_ds)
    width = 0.8 / max(1, n_alg)

    fig, ax = plt.subplots(figsize=(14, 6))
    for i, algo in enumerate(algos):
        times = [results[ds].get(algo, 0) or 0 for ds in datasets]
        ax.bar(x + (i - (n_alg - 1) / 2) * width, times, width, label=algo)

    ax.set_xticks(x)
    ax.set_xticklabels(datasets, rotation=45, ha='right')
    ax.set_ylabel('Time (seconds)')
    ax.set_xlabel('Dataset')
    ax.set_title('Sorting Runtimes by Dataset and Algorithm')
    ax.legend(title='Sort Type')
    fig.tight_layout()
    fig.savefig(out_png)
    print(f"Saved chart to {out_png}")


if __name__ == '__main__':
    results = run_and_save_bench(results_path='benchmark_results.json', max_n=20000)
    plot_results_from_dict(results, out_png='sort_runtimes.png')
