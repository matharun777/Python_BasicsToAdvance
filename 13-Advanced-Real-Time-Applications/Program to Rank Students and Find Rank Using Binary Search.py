'''l=[]
N=2
for i in range(N):
    roll=int(input("enter roll:"))
    marks=int(input("enter marks:"))
    tup=(roll,marks)
    l.append(tup)

def bubble(l):
    for i in range(len(l)):
        for j in range(len(l)-1-i):
            if l[j][1]<l[j+1][1]:
                t=l[j][1]
                l[j][1]=l[j+1][1]
                l[j+1][1]=t

def binary(l,t):
    hi=len(l)-1
    lo=0
    while lo<=hi:
        mid=(lo+hi)//2
        if l[mid]==t:
            return mid
        elif l[mid]>t:
            hi=mid-1
        else:
            lo=mid+1
    return -1
rol=int(input("enter roll:"))
bubble(l)
print(l)
print(binary(l,rol))'''

# Read number of students
n = int(input("Enter number of students: "))

students = []   # list of (roll, marks)

# Read roll number and marks
for i in range(n):
    roll = int(input("Enter roll number: "))
    marks = int(input("Enter total marks: "))
    students.append((roll, marks))

# ---------- Bubble Sort (Descending by Marks) ----------
for i in range(n):
    for j in range(n - 1 - i):
        if students[j][1] < students[j + 1][1]:
            students[j], students[j + 1] = students[j + 1], students[j]

print("\nSorted list (roll, marks):")
print(students)

# ---------- Binary Search by Roll Number ----------
def binary_search(students, target_roll):
    low = 0
    high = len(students) - 1

    while low <= high:
        mid = (low + high) // 2

        if students[mid][0] == target_roll:
            return mid
        elif students[mid][0] > target_roll:
            high = mid - 1
        else:
            low = mid + 1

    return -1

# Read roll number to search
search_roll = int(input("\nEnter roll number to find rank: "))

pos = binary_search(students, search_roll)

if pos != -1:
    print("Student found")
    print("Roll Number:", students[pos][0])
    print("Marks:", students[pos][1])
    print("Rank:", pos + 1)
else:
    print("Student not found")





