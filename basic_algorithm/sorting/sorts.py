def selection_sort(arr):
    l = len(arr)
    for i in range(l):
        curr_min_idx = i
        for j in range(i + 1, l):
            if arr[curr_min_idx] > arr[j]:
                curr_min_idx = j
        arr[curr_min_idx], arr[i] = arr[i], arr[curr_min_idx]
    return arr


# print(selection_sort([3, 4, 5, 1, 2, 33, 9]))


def exchange_sort(arr):

    l = len(arr)

    for i in range(l - 1):
        min_index = i

        for j in range(i + 1, l):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# print(exchange_sort([3, 4, 5, 1, 2, 33, 9]))


def bubble_sort(arr):
    l = len(arr)
    for i in range(l):
        for j in range(1, l - i):
            if arr[j - 1] > arr[j]:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
    return arr


# print(bubble_sort([3, 4, 5, 1, 2, 33, 9]))


def merge(left, right):
    print("landr : ", left, right)
    new_arr = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            new_arr.append(left[i])
            i += 1
        elif left[i] > right[j]:
            new_arr.append(right[j])
            j += 1
        else:
            new_arr.append(left[i])
            new_arr.append(right[j])
            i += 1
            j += 1
    # print("curr_new_arr : ",new_arr,i,j)
    while i < len(left):
        new_arr.append(left[i])
        i += 1
    while j < len(right):
        new_arr.append(right[j])
        j += 1
    # print(new_arr)
    return new_arr


def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    left = arr[: len(arr) // 2]
    right = arr[len(arr) // 2 :]
    left_sorted_arr = merge_sort(left)
    right_sorted_arr = merge_sort(right)
    merged_sorted_arr = merge(left_sorted_arr, right_sorted_arr)
    return merged_sorted_arr


# print(merge_sort([3, 4, 5, 1, 2, 33, 9]))


def partition(arr, i, j):
    low =i
    high = j
    pivot = i
    while i < j:
        while arr[i] <= arr[pivot] and i<=high-1:
            i += 1
        while arr[j] >= arr[pivot] and j>=low+1:
            j -= 1
        # print(i,j)
        if i < j:
            arr[i], arr[j] = arr[j], arr[i]
        # print(arr)
    arr[low], arr[j] = arr[j], arr[low]
    return j


def quick_sort(arr, low, high):
    if low < high:
        partition_idx = partition(arr, low,high)
        # print(partition_idx)
        quick_sort(arr, low, partition_idx - 1)  # left side
        quick_sort(arr, partition_idx + 1, high)  # right side
    return arr


# print(quick_sort([3, 4, 5, 1, 2, 33, 9], 0, 6))
print(quick_sort([3, 4, 5, 1, 2], 0, 4))
