
import random

while True:
 a = random.randint(0, 100)
 attempts = 0
 while True:
     b = int(input("guess a number between 0 and 100:\n"))
     attempts += 1
     if a == b:
        print(f"Correct! You got it in {attempts} attempts.")
        break
        
     elif a > b:
        print("too low")
       
     else:
        print("too high")
 c = input("Play again? (y/n)")
 if c == "y":
    continue
 else:
    print("waiting you to play again soon")
    break