def register_child():
    print("👋 Welcome to Sunshine Kindergarten!")
    print("===================================")

    # Collect child details
    name = input("Child's Name: ")
    age = int(input("Child's Age: "))
    hobbies = input("Child's Hobbies: ")
    allergies = input("Allergies (if any, otherwise type 'None'): ")
    illnesses = input("Illnesses (if any, otherwise type 'None'): ")
    notes = input("Any additional notes or remarks: ")

    # Assign class based on age
    if 1 <= age <= 2:
        classroom = "Class 1 (Age 1-2)"
    elif 3 <= age <= 4:
        classroom = "Class 2 (Age 3-4)"
    elif 5 <= age <= 6:
        classroom = "Class 3 (Age 5-6)"
    else:
        classroom = "Not eligible (outside age range 1-6)"

    # Print summary
    print("\n===================================")
    print("📄 Registration Summary")
    print("Name:", name)
    print("Age:", age)
    print("Hobbies:", hobbies)
    print("Allergies:", allergies)
    print("Illnesses:", illnesses)
    print("Notes:", notes)
    print("Assigned Classroom:", classroom)
    print("✅ Registration completed successfully!")

# Run the program
register_child()
