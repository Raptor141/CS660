import csv
import random
import time
import tracemalloc
from typing import Callable, List, Dict, Any


# ------------------------------------------------------------
# Sorting algorithms
# Each function accepts a list of integers and returns a sorted list.
# ------------------------------------------------------------

def quick_sort(values: List[int]) -> List[int]:
    """Iterative in-place quick sort using Hoare-style partitioning."""
    arr = values

    if len(arr) < 2:
        return arr

    stack = [(0, len(arr) - 1)]

    while stack:
        low, high = stack.pop()

        while low < high:
            i, j = low, high
            pivot = arr[(low + high) // 2]

            while i <= j:
                while arr[i] < pivot:
                    i += 1
                while arr[j] > pivot:
                    j -= 1

                if i <= j:
                    arr[i], arr[j] = arr[j], arr[i]
                    i += 1
                    j -= 1

            # Process the smaller partition immediately and push
            # the larger partition to keep the stack small.
            if (j - low) < (high - i):
                if i < high:
                    stack.append((i, high))
                high = j
            else:
                if low < j:
                    stack.append((low, j))
                low = i

    return arr


def merge_sort(values: List[int]) -> List[int]:
    """Bottom-up merge sort."""
    arr = values
    n = len(arr)

    if n < 2:
        return arr

    temp = [0] * n
    width = 1

    while width < n:
        for left in range(0, n, 2 * width):
            mid = min(left + width, n)
            right = min(left + 2 * width, n)

            i, j, k = left, mid, left

            while i < mid and j < right:
                if arr[i] <= arr[j]:
                    temp[k] = arr[i]
                    i += 1
                else:
                    temp[k] = arr[j]
                    j += 1
                k += 1

            while i < mid:
                temp[k] = arr[i]
                i += 1
                k += 1

            while j < right:
                temp[k] = arr[j]
                j += 1
                k += 1

        arr, temp = temp, arr
        width *= 2

    # If the final result is in the temporary buffer, copy it back
    # so the function consistently returns the caller's list object.
    if arr is not values:
        values[:] = arr

    return values


def heap_sort(values: List[int]) -> List[int]:
    """In-place heap sort."""
    arr = values
    n = len(arr)

    def sift_down(start: int, end: int) -> None:
        root = start

        while True:
            child = 2 * root + 1
            if child > end:
                break

            if child + 1 <= end and arr[child] < arr[child + 1]:
                child += 1

            if arr[root] < arr[child]:
                arr[root], arr[child] = arr[child], arr[root]
                root = child
            else:
                break

    # Build max heap.
    for start in range((n - 2) // 2, -1, -1):
        sift_down(start, n - 1)

    # Repeatedly move the maximum element to the end.
    for end in range(n - 1, 0, -1):
        arr[0], arr[end] = arr[end], arr[0]
        sift_down(0, end - 1)

    return arr


# ------------------------------------------------------------
# Reusable benchmarking harness
# ------------------------------------------------------------

def benchmark_sort(
    sort_function: Callable[[List[int]], List[int]],
    input_list: List[int],
    iterations: int = 3
) -> Dict[str, Any]:
    """
    Benchmark a sorting function.

    Measures:
      - Average execution time using time.perf_counter()
      - Peak Python memory allocation using tracemalloc

    A fresh copy of the same input is used for every run.
    Timing and memory are measured separately so tracemalloc's
    overhead does not distort the reported execution time.
    """

    if iterations < 1:
        raise ValueError("iterations must be at least 1")

    execution_times = []

    # Timing runs
    for _ in range(iterations):
        data = input_list.copy()

        start_time = time.perf_counter()
        result = sort_function(data)
        end_time = time.perf_counter()

        if result != sorted(input_list):
            raise ValueError(f"{sort_function.__name__} produced an incorrect result.")

        execution_times.append(end_time - start_time)

    average_seconds = sum(execution_times) / iterations
    average_ms = average_seconds * 1000

    # Memory runs
    peak_memory_bytes = 0

    for _ in range(iterations):
        data = input_list.copy()

        tracemalloc.start()
        sort_function(data)
        _, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        peak_memory_bytes = max(peak_memory_bytes, peak)

    peak_memory_mb = peak_memory_bytes / (1024 * 1024)

    return {
        "algorithm": sort_function.__name__,
        "iterations": iterations,
        "average_time_ms": average_ms,
        "peak_memory_mb": peak_memory_mb,
        "time_requirement_met": average_ms < 400,
        "memory_requirement_met": peak_memory_mb < 50,
    }


def print_result(result: Dict[str, Any]) -> None:
    print(f"\nAlgorithm: {result['algorithm']}")
    print(f"Iterations: {result['iterations']}")
    print(f"Average execution time: {result['average_time_ms']:.2f} ms")
    print(f"Peak traced memory: {result['peak_memory_mb']:.2f} MB")
    print(
        "Under 400 ms requirement: "
        f"{'PASS' if result['time_requirement_met'] else 'FAIL'}"
    )
    print(
        "Under 50 MB requirement: "
        f"{'PASS' if result['memory_requirement_met'] else 'FAIL'}"
    )


def save_results_to_csv(results: List[Dict[str, Any]],
                        filename: str = "benchmark_results.csv") -> None:
    fieldnames = [
        "algorithm",
        "iterations",
        "average_time_ms",
        "peak_memory_mb",
        "time_requirement_met",
        "memory_requirement_met",
    ]

    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)


# ------------------------------------------------------------
# Main program
# ------------------------------------------------------------

def main() -> None:
    input_size = 100_000
    iterations = 3

    # Fixed seed makes the benchmark reproducible.
    random.seed(42)
    test_data = [random.randint(0, 1_000_000) for _ in range(input_size)]

    algorithms = [quick_sort, merge_sort, heap_sort]
    results = []

    print("=== Python Sorting Benchmark ===")
    print(f"Input size: {input_size:,} integers")
    print(f"Iterations per algorithm: {iterations}")
    print("\nRequirements:")
    print("1. Sort 100,000 integers in less than 400 ms")
    print("2. Keep peak memory below 50 MB")
    print("3. Provide a reusable benchmarking harness")

    for algorithm in algorithms:
        result = benchmark_sort(algorithm, test_data, iterations)
        results.append(result)
        print_result(result)

    save_results_to_csv(results)

    print("\nResults saved to benchmark_results.csv")
    print("Benchmarking harness requirement: PASS")


if __name__ == "__main__":
    main()
