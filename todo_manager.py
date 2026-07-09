# An interactive To-Do List System
print("=" * 40)
print("             My To-Do List")
print("=" * 40)

# pre-populated list of tasks
tasks = ["Buy groceries", "Finish homework", "Call the dentist"]

# Loop through tasks and number them starting from 1
for i in range(len(tasks)):
    print(f"{i + 1}. {tasks[i]}")

print(f"\nTotal tasks: {len(tasks)}\n") #\n is used to create the gap for visuals

# Show the menu options, part 2
print("What would you like to do?")
print("1. Add a task")
print("2. Remove a task\n")


# Getting the user's choice
choice = input("Choice: ")

# User picks 1, add a new task
if choice == "1":
    new_task = input("Enter new task: ")
    tasks.append(new_task)
    
    # Display updated list
    print("\nUpdated list:")
    for i in range(len(tasks)):
        print(f"{i + 1}. {tasks[i]}\n")
    print(f"Total tasks: {len(tasks)}")

# If user picks 2, remove a task
elif choice == "2":
    # Show current list so user knows what number to pick
    for i in range(len(tasks)):
        print(f"{i + 1}. {tasks[i]}\n")
    
    try:
        task_num = int(input("Enter task number to remove: "))
        
        # Convert from 1-based to 0-based (what Python uses)
        tasks.pop(task_num - 1)
        
        # Display updated list
        print("\nUpdated list:")
        for i in range(len(tasks)):
            print(f"{i + 1}. {tasks[i]}\n")
        print(f"Total tasks: {len(tasks)}")
        
    except ValueError:
        print("Please enter a valid number e.g . 1, 2!")
        print("No task was removed.")
    except IndexError:
        print("That task number doesn't exist!")
        print("No task was removed.")

# If user picks anything else
else:
    print("Invalid choice. Please enter 1 or 2.")

