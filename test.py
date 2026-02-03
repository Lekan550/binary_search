b = [False, False, False, False, False, True, True]

def binary_search_conditon(arr):
    n = len(arr)
    l = 0
    r = n -1

    while l < r:
        m = (l + r) //2

        if b[m]:
            r = m
        else:
            l = m + 1
    return l

print(binary_search_conditon(b))