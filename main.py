# System Specification
# You are required to design, implement and test a small console-based quiz in Python which performs the description given below.
# The quiz should ask the user(s) 10 questions. The quiz topic can be on any subject of your choice.
# You are required to produce a program which reads in, from the console (command line), ten quiz questions and ten correct
# answers, one correct answer for each question.
# Once you have added these questions to your program, you then need to extend the console (command line) interface so that it:
# 1. Asks the user their name
# 2. Runs through all questions of the quiz and keep a running score of the number of correctly questions answered;
# 3. Once the users have answered all the questions, the system should print out their score out of 10 as well as a percentage
# score on the screen;
# 4. The program should then prompt to ask if anybody else wants to take the quiz. It should then perform steps 1-4 again for the
# next user;
# 5. Once all the users have finished the quiz, the program displays the following:
# a. The name of the user with the highest score (as well as the scores for other users).
# b. The average score of all users.
# 6. You should make use of conditional statements, iterative statements, functions, data structures etc. in your program.
# 7. Your program should suitably handle user errors (e.g., incorrect input type, such as empty answer or name etc.).
# The above describes the basic features that you are expected to attempt for this assessment. Extra marks are available if you can
# extend your program so that it implements the following additional features:
# 1. You can produce a quiz which can ask any number of questions (i.e. not always 10 questions, where users can specify the
# number of questions they want to answer).
# 2. You can ask the questions in a random order.
# 3. The user is shown which questions they got correct and which they got incorrect (as well as showing the correct answer for
# any questions they answered incorrectly).



import random

class Quiz:
    def __init__(self, questions):
# The constructor that Initializes quiz class with a set of questions.
        self.questions = questions
        self.user_scores = {}  # Store names and their scores

    def take_quiz(self, name):
#This method is set up to run the quiz for one user.
        total_available = len(self.questions)
        print(f"\nThere are {total_available} questions available.")

#Setting a while Loop, conditional and a try and catch block for errors to know the number of questions the user wants
        while True:
            try:
                num_q = int(input(f"How many questions would you like to answer (1–{total_available})? "))
                if 1 <= num_q <= total_available:
                    break
                else:
                    print(f"Please enter a number between 1 and {total_available}.")
            except ValueError:
                print("Invalid input! Please enter a valid number.")

# Randomly select and shuffle questions
        selected_items = random.sample(list(self.questions.items()), num_q)
        random.shuffle(selected_items)

        score = 0
        correct_answers = []   # Store correctly answered questions
        wrong_answers = []     # Store wrongly answered ones

        print(f"\nStarting quiz for {name} ({num_q} questions)...\n")

        for question, answer in selected_items:
            user_answer = input(question + " ").strip()
            if not user_answer:
                print("Please enter an answer.\n")
                continue

            if user_answer.lower() == answer.lower():
                print("Correct!\n")
                score += 1
                correct_answers.append(question)
            else:
                print(f"Wrong! The correct answer was {answer}\n")
                wrong_answers.append((question, answer))

        percentage = (score / num_q) * 100
        print(f"{name}, your score: {score}/{num_q} ({percentage:.1f}%)\n")

        # Store user score
        self.user_scores[name] = score

        # Show detailed summary
        print("Quiz Summary: ")
        if correct_answers:
            print("\nCorrect Answers:")
            for q in correct_answers:
                print(f" - {q}")
        if wrong_answers:
            print("\nIncorrect Answers:")
            for q, a in wrong_answers:
                print(f" - {q} → Correct answer: {a}")
        print("\n" + "-" * 40 + "\n")

# method for getting the highest score with the user's name and score of the top performer
    def get_highest_score(self):
        top_user = max(self.user_scores, key=self.user_scores.get)
        top_score = self.user_scores[top_user]
        return top_user, top_score

# method for getting the average score of all participant
    def calculate_average(self):
        total_score = sum(self.user_scores.values())
        count = len(self.user_scores)
        return total_score / count
#method to show results and the top or best performer in the quiz
    def show_results(self):
        print("Final Quiz Results:")
        for user, score in self.user_scores.items():
            print(f"{user}: {score} points")

        top_user, top_score = self.get_highest_score()
        avg_score = self.calculate_average()
        print(f"\n Highest Scorer: {top_user} with {top_score} points")
        print(f"Average Score: {avg_score:.1f} points")

#Question Function with a dict holding the key value pairs
def main():
    questions = {
        "Who is the author of \"To kill a mockingbird \"?": "Harper Lee",
        "Who is the author of \"Animal Farm \"?": "George Orwell",
        "Who is the author of \"The Great Gatsby\"?": "F. Scott Fitzgerald",
        "Who is the author of \"Pride and Prejudice \"?": "Jane Austen",
        "Who wrote 'Romeo and Juliet'?": "william Shakespeare",
        "Who is the author of \"The Godfather \"?": "Mario Puzo",
        "Who is the author of \"Things Fall Apart \"?": "Chinua Achebe",
        "Who is the author of \"Becoming \"?": "Michelle Obama",
        "Who is the author of \"The Alchemist \" ?": "Paulo Coelho",
        "Who is the author of \"The Da Vinci Code \"?": "Dan Brown"
    }

    quiz = Quiz(questions)

    while True:
        name = input("Enter your name: ").strip()
        if not name:
            print("Name cannot be empty.")
            continue

        quiz.take_quiz(name)

        again = input("Does another user want to play? (yes/no): ").lower()
        if again != "yes":
            break

    quiz.show_results()

if __name__ == "__main__":
    main()
