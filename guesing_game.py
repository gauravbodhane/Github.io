import random


easy_word = ['apple','train','tiger', 'money','india','cat',]
medium_word =['python','bottle','monkey','planet','laptop','citadel']
hard_word =['elepant',"diamond","umbrella","computer","mountain","communication"]

print("wellcome to password guesing game !")
print("Choose a Difficulty level:easy , medium or hard")

level = input('Enter difficulty: ').lower()
if level == 'easy':
    secret =random.choice(easy_word)
elif level == 'medium':
    secret = random.choice(medium_word)
elif level == "hard":
    secret = random.choice(hard_word)
else:
    print("INVALID CHOISE. defaulting to easy level")
    secret = random.choise(easy_word)   

attempts = 0 
print("\nGuess the secret password")

while True:
    guess= input("Enter your guess: ").lower()
    attempts +=1

    if guess == secret :
        print(f'Congratulation! You guessed it in {attempts} attempts.')
        break

    hint = ""
    for i in range(len(secret)):
        if i < len(guess) and guess[i] == secret[i]:
            hint += guess[i]
        else:
            hint += "_"
    print("Hint: ", hint)
print("GAME OVER")
