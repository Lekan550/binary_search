a = [-3, -1, 0, 1, 4, 7]

def binary_search(arr, target):
    n = len(arr)
    l = 0
    r = n - 1

    while l <= r:
        m = l + ((r-l) // 2)

        if arr[m] == target:
            return True
        elif target < arr[m]:
            r = m - 1
        else:
            l = m + 1
    return False


print(binary_search(a, 4))
