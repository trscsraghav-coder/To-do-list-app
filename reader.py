def menu():
    print("what would you like to do today?")
    print("1. view tasks")
    print("2. add task")
    print("3. delete task")
    print("4. quit")
    choice = input("what do you want to do, 1,2,3, or 4?")
    return choice


def opt(choice, contents):
    while choice not in ["1", "2", "3", "4"]:
        print("invalid, pick again")
        choice = input("what do you want to do, 1,2,3, or 4?")

    if choice == "1":
        print("viewing tasks...")
        with open('text.txt','r') as f:
            contents=f.read()
        print(contents)
    elif choice == "2":
        print("adding task...")
        new_task = input('Write your new task to add(dont use capitials): ')
        with open('text.txt', 'a') as f:
            f.write(new_task + '\n')
        print('Task added!')
    elif choice == "3":
        print("deleting task...")
        delete_task = input('write the task you want to delete: ')
        with open('text.txt', 'r') as f:
            contents = f.read()
        contents = contents.replace(delete_task, '')
        with open('text.txt', 'w') as f:
            f.write(contents)
        print('Task deleted (if it existed).')
    elif choice == "4":
        print("quitting...")
        quit()

with open('text.txt', 'r') as f:
    contents = f.read()
while True:
    user_choice = menu()
    opt(user_choice, contents)
