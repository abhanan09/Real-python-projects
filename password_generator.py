import random
import string

while True:

    print("\n=====WELCOME TO PASSWORD GENERATOR=====")

    try:
        characters_length = int(input("Enter password length: "))

    except ValueError:
        print("Invalid value entered.")
        continue    

    if characters_length <= 0:
        print("Password length cannot be zero!")
        continue

    special_characters = input("Enter special characters you want in your password: ")

    lower_case_characters = string.ascii_lowercase
    upper_case_characters = string.ascii_uppercase
    digits = string.digits

    all_characters = lower_case_characters + upper_case_characters + special_characters + digits

    password = ""

    for i in range(characters_length):

        random_characters = random.choice(all_characters)
        password = password + random_characters

    print(f"\nPassword: {password}")   

    again = input("Generate another?   (yes/no): ")

    if again.lower() == "no":
        break


    
