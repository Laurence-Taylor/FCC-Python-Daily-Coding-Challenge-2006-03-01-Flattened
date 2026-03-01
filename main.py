def is_flat(arr):
    for item in arr:
        if isinstance(item, list):
            return False

    return True

if __name__ == '__main__':
    print(is_flat([1, 2, 3, 4]))
    print('-------')
    print(is_flat([1, [2, 3], 4]))
    print('-------')
    print(is_flat([1, 0, False, True, "a", "b"]))
    print('-------')
    print(is_flat(["a", [0], "b", True]))
    print('-------')
    print(is_flat([1, [2, [3, [4, [5]]]], 6]))