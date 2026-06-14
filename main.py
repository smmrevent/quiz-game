from questions import questions
import random

def int_validation(question: str):
    while True:
        try:
            s = int(input(question))
            return s
        except ValueError:
            print("Please type a digit")

random.shuffle(questions)
print("This is a Quiz Game by smmrevent")
while True:
    quantity = int_validation("How much questions would you like to get?: ")
    if quantity > len(questions) or quantity <= 0:
        print(f'Pick a number between 1 and {len(questions)}')
    else:
        break
score = 0

for number in range(quantity):
    print()
    print(questions[number]["question"])

    random.shuffle(questions[number]["options"])

    for i, option in enumerate(questions[number]["options"],start=1):
        print(f'{i}: {option}')
    while True:
        ans = int_validation("What is your option?: ")
        if ans < 1 or ans > 4:
            print("Please pick a number between 1 and 4")
        else:
            break
    if questions[number]["options"][ans-1] == questions[number]["answer"]:
        score += 1
percent = 100 / quantity * score
print(f'You passed the quiz and got {score} correct answers! It is {percent:.0f}% of the test!')