import random

moves = ['rock', 'paper', 'scissors']


def ai_choice():
    return random.choice(moves)


def player_choice():
    choice = input('Enter your choice: ').lower()
    while choice not in moves:
        print('Please choose rock, paper, or scissors.')
        choice = input('Enter your choice: ').lower()
    return choice

playing = True
player_score = 0
ai_score = 0

while playing:
    AI = ai_choice()
    PLAYER = player_choice()

    print('You chose:', PLAYER)
    print('AI chose:', AI)
    if PLAYER == AI:
        print('Its a draw 😐😐')
    elif PLAYER == 'rock' and AI == 'scissors':
        print('YOU WIN!!!!!!!!!!!!!!🎉')
        player_score += 1
    elif PLAYER == 'paper' and AI == 'rock':
        print('YOU WIN!!!!!!!!!!!!!!🎉')
        player_score += 1
    elif PLAYER == 'scissors' and AI == 'paper':
        print('YOU WIN!!!!!!!!!!!!!!🎉')
        player_score += 1
    elif PLAYER == 'paper' and AI == 'scissors':
        print('YOU LOSE 😭😭👎')
        ai_score += 1
    elif PLAYER == 'rock' and AI == 'paper':
        print('YOU LOSE 😭😭👎')
        ai_score += 1
    elif PLAYER == 'scissors' and AI == 'rock':
        print('YOU LOSE 😭😭👎')
        ai_score += 1
    
    print(f"Score - You: {player_score} | AI: {ai_score}")
    
    if input("Play again? (y/n): ").lower() == 'n':
       print('GAME OVER')
       print(f'FINAL SCORE is AI = {ai_score} and player = {player_score} ')
       
playing = False

