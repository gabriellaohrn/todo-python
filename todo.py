todo_list = []

while True:
    print("\n--- TO DO LISTA ---")
    print("1. Visa lista")
    print("2. Lägg till sak")
    print("3. Ta bort sak")
    print("4. Avsluta")

    choice = input("Välj (1-4): ")

    if choice == "1":
        if not todo_list:
            print("Listan är tom")
        else:
            for i, item in enumerate(todo_list):
                print(i + 1, item)

    elif choice == "2":
        item = input("Vad vill du lägga till? ")
        todo_list.append(item)
        print("Tillagt!")

    elif choice == "3":
        index = int(input("Vilket nummer ska tas bort? ")) - 1
        if 0 <= index < len(todo_list):
            removed = todo_list.pop(index)
            print("Tog bort:", removed)
        else:
            print("Fel nummer")

    elif choice == "4":
        print("Avslutar...")
        break

    else:
        print("Ogiltigt val")
