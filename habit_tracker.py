# Habit Tracker

habits = {}


def add_habit():
    print("\n===== ADD HABIT =====")

    habit = input("Enter habit name: ").strip()

    if habit in habits:
        print("This habit already exists.")
        return

    habits[habit] = 0

    print("Habit added successfully! ✅")


def view_habits():
    print("\n===== YOUR HABITS =====")

    if not habits:
        print("No habits found.")
        return

    for habit, completed in habits.items():
        print(f"{habit} - {completed} day(s) completed")


def complete_habit():
    print("\n===== COMPLETE HABIT =====")

    if not habits:
        print("No habits found.")
        return

    view_habits()

    habit = input("\nEnter habit name to mark as completed: ").strip()

    if habit in habits:
        habits[habit] += 1
        print("Habit completed successfully! 🎉")
    else:
        print("Habit not found.")


def delete_habit():
    print("\n===== DELETE HABIT =====")

    habit = input("Enter habit name to delete: ").strip()

    if habit in habits:
        del habits[habit]
        print("Habit deleted successfully! ✅")
    else:
        print("Habit not found.")


def show_progress():
    print("\n===== HABIT PROGRESS =====")

    if not habits:
        print("No habits found.")
        return

    total_days = sum(habits.values())

    print("Total habits:", len(habits))
    print("Total completed days:", total_days)

    for habit, completed in habits.items():
        print(f"{habit}: {completed} day(s)")


def main():
    while True:
        print("\n==============================")
        print("         HABIT TRACKER")
        print("==============================")
        print("1. Add Habit")
        print("2. View Habits")
        print("3. Complete Habit")
        print("4. Delete Habit")
        print("5. Show Progress")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_habit()

        elif choice == "2":
            view_habits()

        elif choice == "3":
            complete_habit()

        elif choice == "4":
            delete_habit()

        elif choice == "5":
            show_progress()

        elif choice == "6":
            print("\nThank you for using the Habit Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


main();
