# General Knowledge Quiz
# This program asks five questions, checks the answers and keeps score.
# It uses functions, sequence, selection and iteration.
# At the end, it waits for Enter so the window does not close immediately.

def welcome():
    print("Welcome to my General Knowledge Quiz!")
    name = input("What is your name? ")
    print("Hello", name)
    print("Answer each question and press Enter.")
    print("Please use capital letters where needed, for example London.")


def check_answer(answer, correct_answer):
    return answer == correct_answer


def ask_question(question, correct_answer):
    print(question)
    answer = input("Your answer: ")

    if check_answer(answer, correct_answer):
        print("Correct!")
        return 1
    else:
        print("Incorrect. The correct answer is", correct_answer)
        return 0


def play_quiz():
    score = 0
    questions = [
        ["What is the capital of Portugal?", "Lisbon"],
        ["What is the name of Mario's brother?", "Luigi"],
        ["Which country is famous for inventing pizza?", "Italy"],
        ["How many colours are in a rainbow?", "7"],
        ["What is the main ingredient in guacamole?", "Avocado"]
    ]

    for question in questions:
        score = score + ask_question(question[0], question[1])

    print("Quiz finished!")
    print("Your final score is", score, "out of 5")


# Start the quiz
welcome()
play_quiz()
input("Press Enter to close the quiz...")
