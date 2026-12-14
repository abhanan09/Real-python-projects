def add_note():

    note = input("Write the note: ")

    file = open("notes.txt", "a")
    file.write(note + "\n")
    file.close()

    print("Note saved successfully!")


def load_note():

    try:
        file = open("notes.txt", "r")
        notes = file.readlines()
        file.close()

    except FileNotFoundError:
        notes = []
        return notes


def view_notes():

    notes = load_note()

    if len(notes) == 0:
        print("No notes found.")

    else:
        print("----YOUR NOTES----")

        for index, note in enumerate(notes, start=1):
            print(f"{index}. {note.strip()}")


def search_note():

    keyword = input("Enter keywords to search: ")

    notes = load_note()

    found = False
    print("Search results: ")

    for index, note in enumerate(notes, start=1):
        if keyword.lower() in note.lower():
            print(f"{index}. {note.strip()}")
            found = True

    if not found:
        print("No notes found")


def edit_note():

    notes = load_note()

    if len(notes) == 0:
        print("No notes available to edit.")
        return

    print("\n----YOUR NOTES----")

    for index, note in enumerate(notes, start=1):
        print(f"{index}. {note.strip()}")

    try:
        note_number = int(input("Enter note number to edit: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= note_number <= len(notes):
        new_note = input("Enter new note: ")
        notes[note_number - 1] = new_note + "\n"

        file = open("notes.txt", "w")
        file.writelines(notes)
        file.close()

        print("Note edited succesfully!")

    else:
        print("Invalid note number.")


def delete_note():

    notes = load_note()

    if len(notes) == 0:
        print("No notes found!")

    else:
        print("\n----YOUR NOTES----")

        for index, note in enumerate(notes, start=1):
            print(f"{index}. {note.strip()}")

    try:
        note_number = int(input("Enter note number to delete: "))

    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= note_number <= len(notes):
        del notes[note_number - 1]

        file = open("notes.txt", "w")
        file.writelines(notes)
        file.close()

        print("Note deleted successfully!")

    else:
        print("Invalid note number")


while True:
    print("\n=====NOTES APP=====")
    print("1. Add note")
    print("2. View notes")
    print("3. Search note")
    print("4. Edit note")
    print("5. Delete note")
    print("6. Exit")

    menu_choice = input("Enter your choice: ")

    if menu_choice == "1":
        add_note()

    elif menu_choice == "2":
        view_notes()

    elif menu_choice == "3":
        search_note()

    elif menu_choice == "4":
        edit_note()

    elif menu_choice == "5":
        delete_note()

    elif menu_choice == "6":
        print("THANK YOU FOR USING NOTES APP!")
        break

    else:
        print("Invalid choice.")
