import random

Number_to_guess = random.randrange(1,100)



lifes = 5

while lifes > 0:
  Gamer_choice = int(input("Enter any number from 1 to 100: "))

  if Gamer_choice == Number_to_guess:
    print("You successfuly guessed the number, you won!!!")
    break
  
  if Gamer_choice < Number_to_guess:
     print("Higer!")
     lifes -= 1
     print("lifes left:",lifes)
     continue


  if Gamer_choice > Number_to_guess:
     print("Lower!")
     lifes -=1
     print("lifes left:",lifes)
     continue
print("Number was:",Number_to_guess)