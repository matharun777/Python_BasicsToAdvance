f1 = open("marks.txt", "r")
lines = f1.readlines()
f3 = open("topstudents.txt", "w")

total = 0
count = 0

# Step 1: Calculate average marks
for line in lines:
    parts = line.split()
    marks = int(parts[1])
    total += marks
    count += 1

avg = total / count

# Step 2: Write students scoring above average
for line in lines:
    parts = line.split()
    marks = int(parts[1])
    if marks > avg:
        f3.write(line)

f1.close()
f3.close()
