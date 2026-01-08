n = int(input("Enter the number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))
key = int(input("Enter element to search: "))

found = False

for i in range(n):
    if arr[i] == key:
        print("Element found at index", i)
        found = True
        break

if not found:
    print("Element not found")
