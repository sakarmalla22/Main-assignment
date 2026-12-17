import random 

#Makes a random number 
number = random.randint(1,100)
#how many times person has guessed
guess = 0

#Repeats until person has guessed more than 5 times
while guess < 5:

    guess_num = int(input("Guess a number between 1-100: "))

    #checks if number is correct, higher or lower
    if guess_num == number: 
        print("You guessed the right number!")
        break
    elif guess_num > number:
        print("Number is lower")
        guess = guess + 1 
    elif guess_num < number:
        print("number is higher")
        guess = guess + 1 

#if max guesses reached prints loss
if guess == 5:
    print("Ran out of guesses, number was " + str(number))

