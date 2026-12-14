scores = [
    {"name": "Foxy", "score": 4},
    {"name": "Ali", "score": 3},
    {"name": "Ayesha", "score": 5},
]

sorted_list = sorted(scores, key=lambda x: x["score"], reverse=True)
print(sorted_list)

#------------------------


for line in raw_lines:
    clean_line = line.strip()
    parts = clean_line.split(",")
    name = parts[0]
    score_value = int(parts[1])
    high_score_list.append({"name" : name , "score" : score_value})
    \


    while True:

    print("\n=====WELCOME TO CONTACT SAVER=====")
    print("1. Add contact")
    print("2. View contacts")
    print("3. Search contacts")
    print("4. Delete contact")
    print("5. Exit")

    menu_choice = input("Enter your choice: ")
