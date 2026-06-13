import random
import timeit


def insertion_sort(arr: list) -> list:
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

    return arr


def merge_sort(arr: list) -> list:
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return merge(left_half, right_half)


def merge(left: list, right: list) -> list:
    sorted_list = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list


def timsort(arr: list) -> list:
    # встроенная сортировка Python (Timsort)
    return sorted(arr)


def make_data(size: int, kind: str) -> list:
    base = [random.randint(0, 1_000_000) for _ in range(size)]
    if kind == "random":
        return base
    if kind == "sorted":
        return sorted(base)
    if kind == "reversed":
        return sorted(base, reverse=True)
    raise ValueError(f"unknown kind: {kind}")


def measure(sort_func, data: list, number: int) -> float:
    total = timeit.timeit(lambda: sort_func(data.copy()), number=number)
    return total / number


def main():
    algorithms = {
        "insertion": insertion_sort,
        "merge": merge_sort,
        "timsort": timsort,
    }
    sizes = [100, 1000, 10_000]
    kinds = ["random", "sorted", "reversed"]

    repeats = {100: 50, 1000: 10, 10_000: 2}

    for kind in kinds:
        print(f"\n=== Data: {kind} ===")
        print(f"{'size':>8} | {'insertion':>12} | {'merge':>12} | {'timsort':>12}")
        print("-" * 54)
        for size in sizes:
            data = make_data(size, kind)
            number = repeats[size]
            row = {}
            for name, func in algorithms.items():
                row[name] = measure(func, data, number)
            print(f"{size:>8} | {row['insertion'] * 1000:>10.3f}ms | "
                  f"{row['merge'] * 1000:>10.3f}ms | {row['timsort'] * 1000:>10.3f}ms")


if __name__ == "__main__":
    main()
