questions = [
    {"question" : "What comes after 19?" , "options" : ["20" , "40" , "18"] , "answer" : "20"},
    {"question" : "When was pakistan made?" , "options" : ["1942", "1947", "1948"] , "answer" : "1947"},
    {"question": "what is 5+5", "options": ["20", "5", "10"], "answer": "10"},
    {"question": "what is capital of Pakistan", "options": ["Istanbul", "Islamabad", "Paris"], "answer": "Islamabad"},
    {"question": "Who is mayor of New York?", "options": ["Zohran Mamdani", "Yousaf Ali", "christ Jordan"], "answer" : "Zohran Mamdani"}
]

score = 0 

for q in questions:
    print(q["question"])

    for option in q["options"]:
        print(option) 

    user_answer = input("Enter your answer: ")

    if user_answer.lower() == q["answer"].lower():
        print("Correct answer!")
        score += 1

    else:
        print("Incorrect answer!")

    print(f"Score: {score}")

print(f"You got {score} out of {len(questions)}!")

user_name = input("Enter your name: ")

try:
    with open("high_scores.txt", "r") as file:
      raw_lines = file.readlines()

except FileNotFoundError:
    print("No scores exist yet!")
    raw_lines = []

high_scores_list = []

for line in raw_lines:
    clean_line = line.strip()
    if not clean_line:
        continue

    parts = clean_line.split(",")
    if len(parts) != 2:
        continue

    name = parts[0]
    try:
        score_value = int(parts[1])

    except ValueError:
        continue     
    high_scores_list.append({"name" : name , "score" : score_value})

new_score = {"name" : user_name , "score" : score}
high_scores_list.append(new_score)

print(f"High scores: {high_scores_list}")

sorted_list = sorted(high_scores_list, key=lambda x: x["score"] , reverse= True)
top_three = sorted_list[:3]
print(f"{top_three}")

lines_to_write = []

for entry in sorted_list:
    line_text = f"{entry['name']},{entry['score']}\n"
    lines_to_write.append(line_text)

with open("high_scores.txt" , "w") as file:
  file.writelines(lines_to_write)


print("\n====TOP SCORES====")
for entry in top_three:
    print(f"{entry['name']}: {entry['score']}")




