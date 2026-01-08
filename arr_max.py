n = int(input("Enter the number: "))
arr = list(map(int, input("Enter elements: ").split()))

if n == 0 or len(arr) == 0:
    print("Array is empty")
else:
    max_element = arr[0]
    for i in range(1, len(arr)):
        if arr[i] > max_element:
            max_element = arr[i]

    print("Maximum element:", max_element)
