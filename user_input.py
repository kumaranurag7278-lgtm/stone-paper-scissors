def user_choice():
    valid_choices = ["rock", "paper", "scissors","exit"]
    while True:
        choice = input("choice -: rock/paper/scissors/exit").lower().strip()
        if choice in valid_choices:
            return choice
        else :
            print("invalid input")
            



        

