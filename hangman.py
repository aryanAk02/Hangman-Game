import random
stages=['''
 +---+
 |   |
 O   |
/|\  |
/\   |
     |
=======      
''',
'''
 +---+
 |   |
 O   |
/|\  |
/    |
     |
=======
''',
'''
 +---+
 |   |
 O   |
/|\  |
     |
     |
=======
''',  
'''
 +---+
 |   |
 O   |
/|   |
     |
     |
=======
''',    
'''
 +---+
 |   |
 O   |
 |   |
     |
     |
=======
''',    
'''
 +---+
 |   |
 O   |
     |
     |
     |
=======
''',   
'''
 +---+
 |   |
     |
     |
     |
=======
'''              
]

lives=6
words=["camel","apple","chocolate","baboon"]
choosen_word=random.choice(words)
print(choosen_word)

placeholder=""
for letter in choosen_word:
    placeholder+="_"
print(placeholder)

game_over=False
letter_list=[]
while not game_over:
        guess=input("Guess a letter: ").lower()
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
                lives-=1
                if lives==0:
                        game_over=True
                        print("\nGame Over")
                        print("You Lose")
        if "_" not in display:
                game_over=True
                print("\nGame Over")
                print("You Win")

        print(stages[lives])
       
