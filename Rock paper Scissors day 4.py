import random
print("Welcome to the legend of RPS: LETS PLAY!")

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

#make the images into a list a
game_set_image =[rock,paper,scissors]
# player input
game_set_player = int(input("Choose a number to play, \'0' is Rock, \'1' is Paper, \'2' is Scissors\n"))

#in case of an invalid input
if game_set_player <0 or game_set_player >2:
    print("Invalid Input! Please choose a number between 0 and 2")
else:
    #Link Players choice with image
    print(f"Player chose: {game_set_image[game_set_player-1]}")
    #Computers random choice
    game_set_random = random.randint(0,2)
    print(f"Computer chose: {game_set_image[game_set_random]}")
    # Logic to determine draw
    if game_set_player == game_set_random:
        print("Draw Game! PLAY AGAIN!")
    elif ((game_set_player == 0 and game_set_random == 2)
          or (game_set_player == 1 and game_set_random == 20)
          or (game_set_player == 2 and game_set_random == 1)):
        print("You Win!")
    else:
        print("You Lose!")


