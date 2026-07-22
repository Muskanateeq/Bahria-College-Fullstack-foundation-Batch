# loop
# students = ["Maliha", "Amna", "Zainab", "Faiza"]

# for i in students:
#     print(i)

# for i in range(1, 1000):
#     print(i)

# #function

# def multiply_numbers(num1, num2):
#     return num1 * num2

# print(multiply_numbers(10, 15))


# num1 = 10
# num2 = 20

# print(num1 + num2) #addition
# print(num1 - num2) #subtraction
# print(num1 * num2) #multiply
# print(num1 / num2) #divide
# print(num1 % num2) #modulus
# print(num1 * num2) #Exponantial


# Challenge
# def calculator(a, b , op):
#     if op == "+": return a + b
#     elif op == "-": return a - b
#     elif op == "*": return a * b
#     elif op == "/": return a /b
#     elif op == "%": return a % b
#     else: return a ** b

# value1 = int(input("Enter first value: "))
# value2 = int(input("Enter second value: "))
# op = input("Enter (+,=,*,/,%,**): ")

# print(calculator(value1, value2, op))


# def time_table(n):
#     for i in range(1,11):
#         print(f"{n} x {i} = {n * i}")


# table = int(input("Which table: "))
# time_table(table)


# import random


# def gussing_game():
#     secret = random.randint(1, 100)
#     attempt = 0
#     print("Guess Number from 1 to 1000")

#     while True:
#         guess = int(input("Your guess: "))
#         attempt += 1

#         if guess < secret:
#             print("Too Low, Pick a higher number")
#         elif guess > secret:
#             print("Too higher, pick a lower number")
#         else:
#             print(f"Correct in {attempt} attempts")
#             break


# gussing_game()

# import random

# questions = [
# {
# "question": "Which keyword defines a function in Python?",
# "options": {"A": "func", "B": "def", "C": "function", "D": "define"},
# "answer": "B"
# },
# {
# "question": "What is the output of type(5)?",
# "options": {"A": "str", "B": "float", "C": "int", "D": "bool"},
# "answer": "C"
# },
# {
# "question": "Which loop uses range() to repeat N times?",
# "options": {"A": "while", "B": "for", "C": "loop", "D": "repeat"},
#  "answer": "B"
# },
# {
#  "question": "Which symbol starts a comment in Python?",
#  "options": {"A": "//", "B": "<!--", "C": "#", "D": "**"},
#  "answer": "C"
# },
# {
#  "question": "What data type is the value True?",
#  "options": {"A": "int", "B": "bool", "C": "str", "D": "float"},
#  "answer": "B"
# },
# {
# "question": "Which operator checks if two values are equal?",
# "options": {"A": "=", "B": "==", "C": "!=", "D": "==="},
# "answer": "B"
# },
# {
# "question": "Which function reads text typed by the user?",
# "options": {"A": "input()", "B": "get()", "C": "scan()", "D": "read()"},
# "answer": "A"
# },
# {
# "question": "How do you correctly start an if statement?",
#  "options": {"A": "if x then", "B": "if (x);", "C": "if x:", "D": "when x:"},
#  "answer": "C"
# },
# {
#  "question": "Which data type stores key-value pairs?",
#  "options": {"A": "list", "B": "tuple", "C": "dictionary", "D": "set"},
#  "answer": "C"
# },
# {
#  "question": "What does len([1, 2, 3]) return?",
#  "options": {"A": "2", "B": "3", "C": "1", "D": "Error"},
#  "answer": "B"
# },
# ]

# def ask_question(q_num, q_data):
#  """Show one question with options, return the user's validated choice."""
#  print(f"\nQuestion {q_num}: {q_data['question']}")

#  for option in q_data["options"]:
#     print(f"- {option}")

#  while True:
#     choice = input("Your answer: ").strip().lower()

#     for option in q_data["options"]:
#         if choice == option.lower():
#             return option

#     print("Invalid option. Please type one of the options exactly as shown.")


# def check_answer(user_choice, correct_choice):
#  """Return True if the user's choice matches the correct answer."""
#  return user_choice == correct_choice

# def show_score(score, total):
#  """Print the final score and percentage."""
#  percent = (score / total) * 100
#  print("\n" + "=" * 30)
#  print(f"You scored {score} out of {total}")
#  print(f"Percentage: {percent:.1f}%")
#  print("=" * 30)


# def run_quiz():
#  score = 0
#  results = []

#  for i, q in enumerate(questions, start=1):
#     user_choice = ask_question(i, q)
#     correct = check_answer(user_choice, q["answer"])

#     if correct:
#         print("Correct!")
#         score += 1
#     else:
#         print(f"Wrong! The correct answer was {q['answer']}.")

#     results.append((q["question"], q["answer"], user_choice, correct))

#  show_score(score, len(questions))

#  print("\nAnswer Review:")
#  for question, correct_ans, user_ans, correct in results:
#     status = "Correct" if correct else "Wrong"
#     print(f"{status}: {question}")
#     print(f" Correct answer: {correct_ans} | Your answer: {user_ans}")


# if __name__ == "__main__":
#  print("Welcome to the Python Quiz Game!")
#  run_quiz()


# import random

# questions = [
#     {
#         "question": "Which keyword defines a function in Python?",
#         "options": ["func", "def", "function", "define"],
#         "answer": "def"
#     },
#     {
#         "question": "What is the output of type(5)?",
#         "options": ["str", "float", "int", "bool"],
#         "answer": "int"
#     },
#     {
#         "question": "Which loop uses range() to repeat N times?",
#         "options": ["while", "for", "loop", "repeat"],
#         "answer": "for"
#     },
#     {
#         "question": "Which symbol starts a comment in Python?",
#         "options": ["//", "<!--", "#", "**"],
#         "answer": "#"
#     },
#     {
#         "question": "What data type is the value True?",
#         "options": ["int", "bool", "str", "float"],
#         "answer": "bool"
#     },
#     {
#         "question": "Which operator checks if two values are equal?",
#         "options": ["=", "==", "!=", "==="],
#         "answer": "=="
#     },
#     {
#         "question": "Which function reads text typed by the user?",
#         "options": ["input()", "get()", "scan()", "read()"],
#         "answer": "input()"
#     },
#     {
#         "question": "How do you correctly start an if statement?",
#         "options": ["if x then", "if (x);", "if x:", "when x:"],
#         "answer": "if x:"
#     },
#     {
#         "question": "Which data type stores key-value pairs?",
#         "options": ["list", "tuple", "dictionary", "set"],
#         "answer": "dictionary"
#     },
#     {
#         "question": "What does len([1, 2, 3]) return?",
#         "options": ["2", "3", "1", "Error"],
#         "answer": "3"
#     }
# ]


# def ask_question(q_num, q_data):
#     """Display one question and return validated user input."""

#     print(f"\nQuestion {q_num}: {q_data['question']}")

#     for option in q_data["options"]:
#         print(f"- {option}")

#     while True:
#         choice = input("Your answer: ").strip().lower()

#         for option in q_data["options"]:
#             if choice == option.lower():
#                 return option

#         print("Invalid option. Please type one of the options exactly as shown.")


# def check_answer(user_choice, correct_answer):
#     """Return True if answer is correct."""
#     return user_choice.lower() == correct_answer.lower()


# def show_score(score, total):
#     percent = (score / total) * 100

#     print("\n" + "=" * 35)
#     print(f"Your Score: {score}/{total}")
#     print(f"Percentage: {percent:.1f}%")
#     print("=" * 35)


# def run_quiz():
#     score = 0
#     results = []

#     random.shuffle(questions)

#     for i, question in enumerate(questions, start=1):

#         user_choice = ask_question(i, question)

#         correct = check_answer(user_choice, question["answer"])

#         if correct:
#             print("Correct!")
#             score += 1
#         else:
#             print(f"Wrong! Correct answer is: {question['answer']}")

#         results.append(
#             (
#                 question["question"],
#                 question["answer"],
#                 user_choice,
#                 correct
#             )
#         )

#     show_score(score, len(questions))

#     print("\nAnswer Review")
#     print("-" * 50)

#     for question, correct_ans, user_ans, correct in results:

#         status = "Correct" if correct else "Wrong"

#         print(f"\n{status}")
#         print(f"Question : {question}")
#         print(f"Your Answer : {user_ans}")
#         print(f"Correct Answer : {correct_ans}")


# if __name__ == "__main__":
#     print("Welcome to the Python Quiz Game!")
#     run_quiz()


# import random

# CHOICES = ["rock", "paper", "scissors"]

#  # What each move beats

# WINNING_MOVES = {
#     "rock": "scissors",
#     "scissors": "paper",
#     "paper": "rock",
# }

# def get_player_choice():
#     """Ask the player for a move and validate it."""
#     choice = input("Choose rock, paper, or scissors: ").strip().lower()
#     while choice not in CHOICES:
#         choice = input("Invalid choice. Try rock, paper, or scissors: ").strip().lower()
#     return choice

# def get_computer_choice():
#     """Randomly pick a move for the computer."""
#     return random.choice(CHOICES)

# def decide_winner(player, computer):
#     """Return 'player', 'computer', or 'tie' based on the game rules."""
#     if player == computer:
#         return "tie"
#     if WINNING_MOVES[player] == computer:
#         return "player"
#     return "computer"

# def play_round(player_score, computer_score):
#     """Play one round and return the updated scores."""
#     player = get_player_choice()
#     computer = get_computer_choice()
#     print(f"\nYou chose: {player}")
#     print(f"Computer chose: {computer}")

#     result = decide_winner(player, computer)
#     if result == "tie":
#         print("It's a tie!")
#     elif result == "player":
#         print("You win this round!")
#         player_score += 1
#     else:
#         print("Computer wins this round!")
#         computer_score += 1
#     return player_score, computer_score

# def play_game():
#     player_score = 0
#     computer_score = 0
#     rounds_played = 0
#     print("Welcome to Rock, Paper, Scissors!")

#     while True:
#         player_score, computer_score = play_round(player_score, computer_score)
#         rounds_played += 1
#         print(f"Score -> You: {player_score}  Computer: {computer_score}")
#         again = input("Play another round? (y/n): ").strip().lower()
#         if again != "y":
#             break

#     print("\n" + "=" * 30)
#     print(f"Final score after {rounds_played} rounds")
#     print(f"You: {player_score}   Computer: {computer_score}")
#     if player_score > computer_score:
#         print("You won the match! Congratulations!")
#     elif computer_score > player_score:
#         print("Computer won the match. Better luck next time!")
#     else:
#         print("The match ended in a tie!")

# if __name__ == "__main__":
#     play_game()


# import random

# words = {
#     "Japan": "Known as the Land of the Rising Sun",
#     "Brazil": "Famous for football and the Amazon Rainforest",
#     "Australia": "Country famous for kangaroos",
#     "Germany": "European country known for engineering",
#     "France": "Home of the Eiffel Tower",
#     "China": "Country with the Great Wall",
# }


# def scrambled_word(word):
#     letters = list(word)
#     scrambled = word

#     while scrambled == word:
#         random.shuffle(letters)
#         scrambled = "".join(letters)

#     return scrambled


# def save_score(name, score):
#     with open("score.txt", "a") as file:
#         file.write(f"{name}: {score}\n")


# def show_leaderboard():
#     print("\n========== Leaderboard ==========")

#     try:
#         with open("score.txt", "r") as file:
#             for line in file:
#                 print(line.strip())
#     except FileNotFoundError:
#         print("Score file not found.")


# def play_game():
#     print("======= Word Scramble Game =======")

#     name = input("Enter your name: ")
#     score = 0

#     word_list = list(words.items())
#     random.shuffle(word_list)

#     for answer, hint in word_list:

#         scramble = scrambled_word(answer)
#         attempts = 3

#         print(f"\nScrambled word: {scramble}")

#         while attempts > 0:

#             guess = input("Guess the word (or type 'hint'): ")

#             if guess.lower() == "hint":
#                 print("Hint:", hint)
#                 continue

#             if guess.lower() == answer.lower():
#                 print("✅ Correct!")
#                 score += 10
#                 break

#             attempts -= 1
#             print(f"❌ Wrong! Attempts left: {attempts}")

#         if attempts == 0:
#             print(f"The correct word was: {answer}")

#     print("\n========== Game Over ==========")
#     print(f"{name}, your score is: {score}")

#     save_score(name, score)

#     show_leaderboard()


# if __name__ == "__main__":
#     play_game()


# import random


# def create_board(pairs=6):
#     symbols = list("ABCDEFGHIJKL")[:pairs]
#     cards = symbols * 2
#     random.shuffle(cards)
#     return cards


# def display_board(cards, revealed):
#     print("\n " + " ".join(
#         str(i) for i in range(len(cards))))
#     row = []
#     for i, card in enumerate(cards):
#         if revealed[i]:
#             row.append(card)
#         else:
#             row.append("*")
#     print(" " + " ".join(row))

# def get_choice(prompt, revealed, size):
#     while True:
#         try:
#             choice = int(input(prompt))

#             if 0 <= choice < size and not revealed[choice]:
#                 return choice

#             print("Invalid or already revealed.")

#         except ValueError:
#             print("Enter a valid number.")


# def play_game():
#     print("=== Memory Card Matching Game ===")
#     name = input("Enter your name: ")
#     pairs = 6
#     cards = create_board(pairs)
#     size = len(cards)
#     revealed = [False] * size
#     matched_pairs = 0
#     moves = 0
    
#     while matched_pairs < pairs:
#         display_board(cards, revealed)
#         first = get_choice("Pick first card: ", revealed, size)
#         revealed[first] = True
#         second = get_choice("Pick second card: ", revealed, size)
#         revealed[second] = True
#         display_board(cards, revealed)
#         moves += 1
        
#         if cards[first] == cards[second]:
#             print("It's a match!")
#             matched_pairs += 1
#         else:
#             print("No match! Hiding again.")
#             revealed[first] = False
#             revealed[second] = False

# if __name__ == "__main__":
#     play_game()
    
    
# Students management System
import json
import os

FILE_NAME = "students.json"

def load_data():
 if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        return json.load(file)
 return []

def save_data(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)
        
def add_student(students):
    student_id = input("Enter Student ID: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    grade = input("Enter Grade: ")
    student = {"id": student_id, "name": name,
                "age": age, "grade": grade}
    students.append(student)
    save_data(students)
    print("Student added successfully!\n")
    
def view_students(students):
    if not students:
        print("No students found.\n")
        return
    print("\n--- Student List ---")
    
    for s in students:
        print(f"ID: {s['id']} | Name: {s['name']} | "
        f"Age: {s['age']} | Grade: {s['grade']}")
    print()

def update_student(students):
    student_id = input("Enter Student ID to update: ")
    for s in students:
        if s["id"] == student_id:
            s["name"] = input("Enter new Name: ")
            s["age"] = input("Enter new Age: ")
            s["grade"] = input("Enter new Grade: ")
            save_data(students)
            print("Student updated successfully!\n")
            return
    print("Student not found.\n")  
    
def delete_student(students):
    student_id = input("Enter Student ID to delete: ")
    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            save_data(students)
            print("Student deleted successfully!\n")
            return
    print("Student not found.\n")
    
def main():
    students = load_data()
    while True:
        print("=== Student Management System ===")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            update_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")
            
if __name__ == "__main__":
    main()

