contacts =[]




def add_contact():
    contact_name = input("Enter contact name: ")
    contact_number = input("Enter contact number: ")
    contact_email = input("Enter contact's email: ")

    contacts.append({"name": contact_name , "phone" : contact_number , "email" : contact_email })

    with open("contacts.txt" , "a") as file:
        new_contact = f"{contact_name},{contact_number},{contact_email}\n"
        file.write(new_contact)

    print("Contact saved successfully!")

def view_contacts():

    if not contacts:
        print("No contacts avalaible!")
        return

    print("\n----YOUR CONTACTS----")

    for contact in contacts:
        print(f"Name : {contact['name']}, Phone : {contact['phone']}, Email : {contact['email']}")

try:
    with open("contacts.txt" , "r") as file:
     raw_lines = file.readlines()

except FileNotFoundError:
    raw_lines=[] 

for line in raw_lines:
    clean_line = line.strip()
    if not clean_line:
        continue

    parts = clean_line.split(",")
    if len(parts) != 3:
        continue

    name = parts[0]
    phone = parts[1]
    email = parts[2]

    contacts.append({"name" : name , "phone" : phone , "email" : email})

def search_contacts():

    keyword = input("Enter contact name to search: ")

    found=False

    for contact in contacts:

        if contact['name'].lower() == keyword.lower():
            print(f"Name : {contact['name']} , Phone : {contact['phone']} , Email : {contact['email']}")

            found=True

    if not found:
        print("No contacts found!")


def save_contacts():

    with open("contacts.txt" , "w") as file:

        for contact in contacts:
            line = f"{contact['name']},{contact['phone']},{contact['email']}\n"
            file.write(line)


def delete_contact():

    keyword = input("Enter contact name to delete: ")

    matches = []

    for contact in contacts:

        if contact['name'].lower() == keyword.lower():
            matches.append(contact)

    if len(matches) == 0:
        print("No results found.")
        return

    if len(matches) == 1:
        contacts.remove(matches[0])
        save_contacts()
        print("Contact deleted successfully!")
        return   

    if len(matches) >= 2:

        for index, match in enumerate(matches , start=1):
            print(f"{index}. {match}")

        user_choice = int(input("Select the contact number to delete: "))
        choice_index = int(user_choice) - 1   

        contacts.remove(matches[choice_index])
        save_contacts()

        print("Contact deleted successfully!")


while True:

    print("\n===== CONTACTS APP =====")
    print("1. Add contact")
    print("2. View contacts")
    print("3. Search contacts")
    print("4. Delete contacts")
    print("5. Exit")

    menu_choice = input("Enter your choice: ")

    if menu_choice == "1":
        add_contact()

    elif menu_choice == "2":
        view_contacts()

    elif menu_choice == "3":
        search_contacts()

    elif menu_choice == "4":
        delete_contact()

    elif menu_choice == "5":
        print("-----THANKS FOR USING CONTACTS APP-----")
        break

    else:
        print("Invalid choice!")



        








                 
    
        





    

             
        
        

 