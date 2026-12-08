cards = {}

print("--- Create Your Flashcards ---")
while True:
    q = input("Enter a question (or type 'done' to start quiz): ")
    if q.lower() == "done":
        break
    a = input("Enter the answer: ")
    cards[q] = a

print("\n--- Start Quiz ---")
score = 0

for question, answer in cards.items():
    user_answer = input(f"{question} ")
    if user_answer.strip().lower() == answer.lower():
        print("Correct!\n")
        score += 1
    else:
        print(f"Wrong. The answer is: {answer}\n")

print(f"Quiz finished! Your score: {score}/{len(cards)}")