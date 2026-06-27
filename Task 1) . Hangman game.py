import random
words=["python","apple","chair","ocean","music"]
word=random.choice(words)
guessed_letters=[]
max_attempts=6
while max_attempts>0:
  display=""
  complete=True
  for ch in word:
    if ch in guessed_letters:
      display+=ch+" "
    else:
      display+="_ "
      complete=False
  print(display)
  if complete:
    print("You Won!")
    break
  guess=input("Guess a letter: ").lower()
  if guess in word:
    guessed_letters.append(guess)
  else:
    max_attempts-=1
    print("wrong! Attempts remaining attempts:",max_attempts)
if max_attempts==0:
  print("You lost! The word was:",word)
