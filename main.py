from game_logic import decide_winner
from user_input import user_choice
from computer_input import computer_choice
from score3 import create_score, update_score

def game():
    score = create_score()

    while True:
        user = user_choice()

        if user == "exit":
            print("Game ended.")
            break

        comp = computer_choice()

        print(f"You chose: {user}")
        print(f"Computer chose: {comp}")

        result = decide_winner(user, comp)

        update_score(score, result)

        print(f"Result: {result}")
        print(f"Score → You: {score['user']} | Computer: {score['computer']}")
        print("-" * 30)

game()