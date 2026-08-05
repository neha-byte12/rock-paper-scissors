import random

moves = ('r','p','s')
score = 0
user_wins = {
    'r' : 's',
    's' : 'p',
    'p' : 'r'
}
display_moves = {
    'r' : '🪨',
    'p' : '📃',
    's' : '✂️',
}
("Moves: 'r' for 🪨, 'p' for 📃, 's' for ✂️")
print("Press 1 for exit")
while True:
    bot = random.choice(moves)
    while True:
        user_choice = input("Enter your move: ")
        if user_choice in moves:
            break
        elif user_choice == '1':
            print("Exiting game ....")
            break
        else:
            print("Please Enter valid move")
    if user_choice == '1':
        break
    print(f"You: {display_moves[user_choice]}")
    print(f"Bot: {display_moves[bot]}")
    if user_choice == bot:
        print("Draw")
    else:
        if user_wins[user_choice] == bot:
            print("You win")
            score += 1
        else:
            print(f"Bot wins")
    print()
    print(f"Score: {score}")