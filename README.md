# Number Guessing Game

A simple console-based Number Guessing Game built for the
Think Champ Pvt Ltd Internship Project Assignment.

## Description
The program randomly picks a secret number between 1 and 100.
The player has 7 attempts to guess it. After each guess, the
program tells the player if their guess was "Too High" or
"Too Low". If the player guesses correctly, the game ends and
shows how many attempts were used. If all 7 attempts are used
without a correct guess, the game ends and reveals the number.

## Requirements
- Python 3 installed on your computer

## How to Run
1. Download/copy the file `Number guessing game.py` to your computer.
2. Open a terminal / command prompt in the folder where the file is saved.
3. Run the following command:
   ```
   python "Number guessing game.py"
   ```
4. Follow the on-screen instructions and enter your guess when prompted.
5. After the game ends, you will be asked if you want to play again
   (type `yes` or `no`).

## Features
- Random number generation between 1 and 100
- Exactly 7 attempts per round
- "Too High" / "Too Low" hints after every guess
- Success message showing number of attempts used
- "Game Over" message revealing the number if all attempts are used
- Input validation (won't crash on non-numeric input)
- Option to play again after each round

## Sample Output
```
Welcome to the Number Guessing Game!

I'm thinking of a number between 1 and 100. You have 7 attempts.

Attempt 1:
Enter your guess: 50
Too High

Attempt 2:
Enter your guess: 25
Too Low

Attempt 3:
Enter your guess: 37
Correct! You guessed it in 3 attempts.

Do you want to play again? (yes/no): no

Thanks for playing! Goodbye.
```
