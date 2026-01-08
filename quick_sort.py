def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]          # choose first element as pivot
    left = []
    right = []

    for i in range(1, len(arr)):
        if arr[i] <= pivot:
            left.append(arr[i])
        else:
            right.append(arr[i])

    return quick_sort(left) + [pivot] + quick_sort(right)


n = int(input("Enter the number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))

sorted_arr = quick_sort(arr)

print("Sorted array:", sorted_arr)
