questions = [
    {"q": "Which keyword creates a function?", "options": ["a. func", "b. def", "c. function"], "answer": "b"},
    {"q": "Which collection stores unique values?", "options": ["a. list", "b. tuple", "c. set"], "answer": "c"},
    {"q": "Which method adds one item to a list?", "options": ["a. append", "b. add", "c. insertall"], "answer": "a"},
]
score = 0
for number, item in enumerate(questions, 1):
    print(f"\n{number}. {item['q']}")
    for option in item["options"]: 
        print(option)
    if input("Answer (a/b/c): ").lower().strip() == item["answer"]:
        score += 1
        print("Correct!")
    else: 
        print(f"Correct answer: {item['answer']}")
print(f"Final score: {score}/{len(questions)}")
