import timeit
import random

def insertion_sort(lst):
    data = lst[:]
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = key
    return data

def merge_sort(lst):
    if len(lst) <= 1:
        return lst
    
    mid = len(lst) // 2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    
    return merge(left, right)

def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0
    
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1
            
    merged.extend(left[left_index:])
    merged.extend(right[right_index:])
    return merged

# Функція для тестування
def benchmark():
    sizes = [100, 1000, 5000, 10000]

    print(f"{'Розмір':<10} | {'Вставками':<12} | {'Злиттям':<12} | {'Timsort':<12}")
    print("-" * 55)
    
    for size in sizes:
        test_data = [random.randint(0, size * 2) for _ in range(size)]

        if size <= 5000:
            t_insertion = timeit.timeit(lambda: insertion_sort(test_data), number=1)
            str_insertion = f"{t_insertion:.5f}"
        else:
            str_insertion = "Занадто довго"

        t_merge = timeit.timeit(lambda: merge_sort(test_data), number=1)

        t_timsort = timeit.timeit(lambda: sorted(test_data), number=1)

        print(f"{size:<10} | {str_insertion:<12} | {t_merge:<12.5f} | {t_timsort:<12.5f}")

if __name__ == "__main__":
    benchmark()
