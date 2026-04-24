import random 
import time 

def choose_word(word_list): 
  default_word_list = ["python", "apple", "river"]
  return random.choice(word_list) if word_list else random.choice(default_word_list)

def display_word(word, guessed_letters):
  display = ''.join([letter if letter in guessed_letters else '_' for letter in word])
  print(display)

def save_game_result(word, time_taken, attempts_left):
  with open("game_results.txt", "a") as file:
    file.write(f"Word: {word}, Time: {time_taken:.2f} seconds, Attempts left: {attempts_left}\n")

def finish_game(word, start_time, attempts_left):
  end_time = time.time()
  time_taken = end_time - start_time
  print(f"Congratulations! You've guessed the word '{word}' in {time_taken:.2f} seconds with {attempts_left} attempts left.")
  save_game_result(word, time_taken, attempts_left)

def play_game(word_list=None):
  word = choose_word(word_list)
  guessed_letters = set()
  attempts_left = 5
  start_time = time.time()
  won = False

  while attempts_left > 0:
    display_word(word, guessed_letters)
    guess = input("Guess a letter: ").lower()

    if len(guess) == len(word):
      if guess == word:
        won = True
        break
      attempts_left -= 1
      print(f"Wrong! Attempts left: {attempts_left}")
      continue

    if len(guess) != 1 or not guess.isalpha():
      print("Please enter exactly one letter or the full word.")
      continue

    if guess in guessed_letters:
      print("You already guessed that letter. Try again.")
      continue

    guessed_letters.add(guess)

    if guess in word:
      print("Correct!")
      if all(letter in guessed_letters for letter in word):
        won = True
        break
    else:
      attempts_left -= 1
      print(f"Wrong! Attempts left: {attempts_left}")

  if won:
    finish_game(word, start_time, attempts_left)
    return

  if attempts_left == 0:
    print(f"Game over! The word was '{word}'.")

if __name__ == "__main__": 
  play_game()
