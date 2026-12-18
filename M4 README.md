# General Knowledge Quiz

## About the project

This is a simple Python quiz with five general knowledge questions. It asks for the player's name, checks answers and shows the final score.

## What it does

- Asks five questions.
- Tells the player whether each answer is correct.
- Shows the correct answer when the player gets one wrong.
- Keeps score out of five.
- Waits for Enter at the end before closing.

## What you need

- Python 3
- Visual Studio Code (VS Code) with the Python extension, or Python IDLE

No extra Python libraries are needed.

## How to run the quiz

### In VS Code

1. Download `quiz.py` and save it in a folder.
2. Open that folder in VS Code using **File > Open Folder**.
3. Open `quiz.py`.
4. Select **Terminal > New Terminal**.
5. Type `python quiz.py` and press Enter. On some Windows computers, use `py quiz.py` instead.

### In Python IDLE

1. Open `quiz.py` in IDLE.
2. Press **F5** (or select **Run > Run Module**).

## How to play

1. Enter your name.
2. Read the question and type your answer.
3. Press Enter after each answer.
4. See whether you got it right.
5. After five questions, read your score.
6. Press Enter to close the quiz.

**Note:** Answers must match exactly, including capital letters. For example, `Lisbon` is correct but `lisbon` is not.

## How the code works

The program uses the Python concepts I have been learning:

- **Sequence:** The program welcomes the player, asks questions and shows the score in order.
- **Selection:** `if` and `else` decide whether an answer is correct.
- **Iteration:** A `for` loop repeats the question process.
- **Functions:** The program is divided into smaller parts, each with its own job.

### Functions

- `welcome()` displays the introduction and asks for the player's name.
- `check_answer(answer, correct_answer)` compares the two answers and returns `True` or `False`.
- `ask_question(question, correct_answer)` asks one question and returns `1` for correct or `0` for incorrect.
- `play_quiz()` asks all five questions, adds the points and displays the score.

Questions and answers are kept together in a list. The final `input()` waits for Enter before the program ends.

## Testing

Try answering all five questions correctly and check that the score is 5 out of 5. Then run it again with some wrong answers and check that the score changes. Check that the final message stays visible until Enter is pressed.

## Learning Resources
As I'm new to Python, I've used Youtube Tutorials and online resources and my course materials to help me undersand the concepts of programming. GiHub offical readme guidance helped me understand how to structure and document this project. 

## Author

Pedro Santos
