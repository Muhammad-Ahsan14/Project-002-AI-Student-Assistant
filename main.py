
name = input("Please enter your name: ")
version = "1.1"  # Default version number
role = input("Please enter your role (e.g., student, admin): ")
if role.lower() == "admin":
    version = input("Please enter the version number: ")

print(
     "=" * 40,
     "AI STUDENT ASSISTANT".center(40),
     f"Version {version}".center(40),
     "=" * 40,
     sep="\n"
)

    
print(
    "\n" + f"Welcome, {name}!".center(40))


def display_study_plan():
    print("\nToday's Study Plan:")
    print("1. Review lecture notes")
    print("2. Complete assignments")
    print("3. Practice coding exercises")
    print("4. Read relevant articles or books")
    print("5. Take breaks and stay hydrated")
    print("\n" * 2 + "=" * 40)

def display_motivation():
    print("\nMotivation:")
    print("Believe in yourself and your abilities.")
    print("Stay focused and persistent in your studies.")
    print("Remember that every small step counts towards your goals.")
    print("\n" * 2 + "=" * 40)
def display_university_reminder():
    print("\nUniversity Reminder:")
    print("Don't forget to check your university email for important announcements.")
    print("Stay updated with class schedules and deadlines.")
    print("\n" * 2 + "=" * 40)

def display_project_ideas():
    print("\nProject Ideas:")
    print("1. Develop a web application for student collaboration.")
    print("2. Create a mobile app for time management and productivity.")
    print("3. Build a machine learning model for predicting student performance.")
    print("4. Design an interactive educational game for learning programming.")
    print("\n" * 2 + "=" * 40)

def exit_program():
    print(
         f"\nThank you, {name}!".center(40),
         "See you again.".center(40),
         sep="\n")
    print("\n" * 2 + "=" * 40)
    
while True:

    print(
     "\n1. Today's Study Plan",
     "2. Motivation",
     "3. University Reminder",
     "4. Project Ideas",
     "5. Exit",
     sep="\n"
     )

    choice = input("\nPlease select an option (1-5): ")

    if choice not in ["1", "2", "3", "4", "5"]:
        print("Invalid choice. Please select a valid option.")

    elif choice == "1":
        display_study_plan()
    elif choice == "2":
        display_motivation()
    elif choice == "3":
        display_university_reminder()
    elif choice == "4":
        display_project_ideas()
    elif choice == "5":
        exit_program()
        break        

  
