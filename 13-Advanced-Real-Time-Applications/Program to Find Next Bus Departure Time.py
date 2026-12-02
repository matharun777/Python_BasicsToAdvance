# Read number of buses
n = int(input("Enter number of buses: "))

times = []

# Read bus times
for i in range(n):
    t = input("Enter departure time (HH:MM): ")
    times.append(t)

# ---------- Insertion Sort (Ascending Order) ----------
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# ---------- Binary Search with Next Departure ----------
def binary_search_next(arr, target):
    low = 0
    high = len(arr) - 1
    result = -1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid, True     # exact match found
        elif arr[mid] < target:
            low = mid + 1
        else:
            result = mid         # possible next later time
            high = mid - 1

    return result, False         # no exact match

# Sort the times
insertion_sort(times)
print("Sorted departure times:", times)

# Read target time
target = input("Enter time to search (HH:MM): ")

pos, found = binary_search_next(times, target)

if found:
    print("Bus available at", target)
else:
    print("No bus at this time")
    if pos != -1:
        print("Next bus at", times[pos])
    else:
        print("No later buses today")
