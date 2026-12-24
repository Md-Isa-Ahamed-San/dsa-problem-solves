def binary_search(arr, target):

    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = low + (high - low) // 2
        # print(mid)
        if arr[mid] == target:
            return mid, arr[mid]
        if arr[mid] > target:
            high = mid - 1
        else:
            low = mid + 1

    # print(arr[mid])


print(binary_search([1, 2, 4, 6, 7, 15, 40], 40))
