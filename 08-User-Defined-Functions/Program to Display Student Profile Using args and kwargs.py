def student_profile(name, *subjects, **details):
    print("----- Student Profile -----")
    print("Name   :", name)

    print("Subjects:")
    if subjects:
        for sub in subjects:
            print(" -", sub)
    else:
        print(" - None")

    print("Details:")
    for key, value in details.items():
        print(f" {key.capitalize()} : {value}")

# Function call
student_profile(
    "Tharun",
    "Maths", "Physics", "Computer Science",
    age=20,
    course="B.Tech",
    city="Chennai"
)
