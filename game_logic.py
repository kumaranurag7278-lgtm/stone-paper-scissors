rules = { "rock" : "scissors" , 
"paper" : "rock",  
"scissors" : "paper"} 
def decide_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "draw"
    elif rules[user_choice] == computer_choice:
        return "user"
    else:
        return "computer"
    
    
    
    
    