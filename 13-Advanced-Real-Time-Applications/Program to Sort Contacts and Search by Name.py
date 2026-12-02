# Read number of contacts
n = int(input("Enter number of contacts: "))

contacts = []   # list of (name, phone)

# Read contact details
for i in range(n):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts.append((name, phone))

# ---------- Selection Sort (Ascending by Name) ----------
for i in range(n):
    min_index = i
    for j in range(i + 1, n):
        if contacts[j][0] < contacts[min_index][0]:
            min_index = j
    contacts[i], contacts[min_index] = contacts[min_index], contacts[i]

print("\nSorted contacts:")
print(contacts)

# ---------- Binary Search by Name ----------
def binary_search(contacts, target):
    low = 0
    high = len(contacts) - 1

    while low <= high:
        mid = (low + high) // 2

        if contacts[mid][0] == target:
            return mid
        elif contacts[mid][0] > target:
            high = mid - 1
        else:
            low = mid + 1

    return -1

# Read name to search
search_name = input("\nEnter name to search: ")

pos = binary_search(contacts, search_name)

if pos != -1:
    print("Contact found")
    print("Name :", contacts[pos][0])
    print("Phone:", contacts[pos][1])
else:
    print("Contact not found")
