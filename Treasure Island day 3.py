print(r'''
                    ____...------------...____
               _.-"` /o/__ ____ __ __  __ \o\_`"-._
             .'     / /                    \ \     '.
             |=====/o/======================\o\=====|
             |____/_/________..____..________\_\____|
             /   _/ \_     <_o#\__/#o_>     _/ \_   \
             \_________\####/_________/
              |===\!/========================\!/===|
              |   |=|          .---.         |=|   |
              |===|o|=========/     \========|o|===|
              |   | |         \() ()/        | |   |
              |===|o|======{'-.) A (.-'}=====|o|===|
              | __/ \__     '-.\uuu/.-'    __/ \__ |
              |==== .'.'^'.'.====|
          jgs |  _\o/   __  {.' __  '.} _   _\o/  _|
              `""""-""""""""""""""""""""""""""-""""`
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")

direction_temple =str(input("To locate The lost Temple Of Arcas choose left or right\n")).lower()
if direction_temple == "left":
    print("You've Located The Lost Temple")
    dragon_guide =input("You're at the Temples cliff. "
                            "Will you wait for the Dragon or Swing on the vines (wait or swing)\n").lower()
    if dragon_guide == "wait":
        print("The dragon has arrived, he will take you to the sanctuary. ")
        orb_choice = input("You are in the sanctuary, the dragon has left you with 3 orbs."
                       "You have 3 orbs in front of you, choose one (orange, blue, red)\n").lower()
        if orb_choice == "orange":
            print("Congratulations! You've found the key to the oracle, you may be granted 5 wishes")
        elif orb_choice == "blue":
            print("Water has filled the room, you're dead, GAME OVER")
        elif orb_choice == "red":
            print("You're dead, the dragon burnt you to a crisp, GAME OVER")
        else:
            print("Invalid choice, the sanctuary crumbles. You're dead")
    else:
        print("The vine cut, you fell into the valley of the undead")
else:
   print("You were located by cannibals you're dead, Game Over")












