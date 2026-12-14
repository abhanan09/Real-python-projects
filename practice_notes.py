while True:
    print("\n======NOTES APP======")
    print("1. Add Note")
    print("2. View Notes")
    print("3. Search Note")
    print("4. Edit Notes")
    print("5. Delete Note")
    print("6. Exit")

    menu_choice = input("Enter your choice: ")

    if menu_choice == "1":
        note = input("Write the note: ")
        file = open("notes.txt", "a")

        file.write(note + "\n")
        file.close()

        print("Note Added Successfully")

    elif menu_choice == "2":
        file = open("notes.txt", "r")
        notes = file.readlines()
        file.close()

        if len(note) == 0:
            print("No notes found.")

        else:
            print("\n Your Notes: ")

        for index, note in enumerate(notes, start=1):
            print(f"{index}. {note.strip()}")

    elif menu_choice == "3":
        keyword = input("Enter keyword to search: ")

        file = open("notes.txt", "r")
        notes = file.readlines()
        file.close()

        found = False

        for index, note in enumerate(notes, start=1):
            if keyword.lower() in note.lower():
                print(f"{index}. {note.strip()}")
                found = True

        if not found:
            print("No matching note found.")

    elif menu_choice == "4":
        file = open("notes.txt", "r")
        notes = file.readlines()
        file.close()

        if len(notes) == 0:
            print("No notes available to edit.")

        else:
            print("\n YOUR NOTES")

            for index, note in enumerate(notes, start=1):
                print(f"{index}. {note.strip()}")

            note_number = int(input("Enter note number to edit: "))

        if 1 <= note_number <= len(notes):
            new_note = input("Enter new note: ")
            notes[note_number - 1] = new_note + "\n"

            file = open("notes.txt", "w")
            file.writelines(notes)
            file.close()

            print("Note edited successfully!")

        else:
            print("Invalid note number.")

    elif menu_choice == "5":
        file = open("notes.txt", "r")
        notes = file.readlines()
        file.close()

        if len(notes) == 0:
            print("No notes found.")

        else:
            print("\n YOUR NOTES")

            for index, note in enumerate(notes, start=1):
                print(f"{index}. {note.strip()}")

            choice = int(input("Enter note number to delete: "))

            if 1 <= choice <= len(notes):
                del notes[choice - 1]

                file = open("notes.txt", "w")
                file.writelines(notes)
                file.close()

                print("Note deleted successfullly!")

            else:
                print("Invalid note number!")

    elif choice == "6":
        print("Thank you for using the notes app!")
        break

    else:
        print("Invalid choice! Please enter correct number")
