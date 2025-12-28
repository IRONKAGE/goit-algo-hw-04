def merge_two_lists(left, right):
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

def merge_k_lists(lists):
    if not lists:
        return []
    if len(lists) == 1:
        return lists[0]

    mid = len(lists) // 2
    left_merged = merge_k_lists(lists[:mid])
    right_merged = merge_k_lists(lists[mid:])
    
    return merge_two_lists(left_merged, right_merged)

# Приклад використання:
lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
print("Відсортований список:", merge_k_lists(lists))
