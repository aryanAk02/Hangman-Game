import random
import hangman_words
import hangman_stages
import hangman_logo


lives=6
print("\n*****WELCOME TO HANGMAN GAME*****")
print(hangman_logo.logo)

choosen_word=random.choice(hangman_words.words_list)
print(choosen_word)

placeholder=""
for letter in choosen_word:
    placeholder+="_"
print(placeholder)

game_over=False
letter_list=[]
while not game_over:

        print(f"\n<<<<You have {lives} lives left>>>>")
        guess=input("\nGuess a letter: ").lower()

        if guess in letter_list:
                print("you have already guessed "+guess)

        display=""
        for letter in choosen_word:
                if letter==guess:
                        display+=letter
                        letter_list.append(letter)
                elif letter in letter_list:
                        display+=letter
                else:
                        display+="_"
        print(display)
        
        if guess not in choosen_word:
                print("Oops you got it wrong!. Letter "+guess+" is not in choosen word")
                lives-=1
                if lives==0:
                        game_over=True
                        print("\nGame Over")
                        print("****You Lose****")
        if "_" not in display:
                game_over=True
                print("\nGame Over")
                print("****You Win****")

        print(hangman_stages.stages[lives])
       
