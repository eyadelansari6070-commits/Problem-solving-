# Create a program where the user enters a sentence and a secret number (key).
# The program should modify each character in the sentence by shifting it according to the secret number.
# Finally, it should print the modified text.
import os
import string 
import time 
def clear():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def sleep():
    time.sleep(1)

class Encode:
    def __init__(self,shift,sentence):
        self.shift = shift
        self.sentence = sentence

    def get_sentence(self):
        letters = (string.ascii_lowercase)

        self.new_sentence = []
        for letter in self.sentence:
            if letter in letters:
                self.new_sentence.append(letters[(letters.index(letter) + self.shift)%len(letters)])
            else:
                self.new_sentence.append(letter)
        result = "".join(self.new_sentence)
        print(f'Your new sentence is : {result}')

class Decode(Encode):
    def __init__(self,shift,sentence):
        super().__init__(shift,sentence)

    def get_sentence(self):
        letters = (string.ascii_lowercase)

        self.new_sentence = []
        for letter in self.sentence:
            if letter in letters:
                self.new_sentence.append(letters[(letters.index(letter) - self.shift)%len(letters)])
            else:
                self.new_sentence.append(letter)
        result = "".join(self.new_sentence)
        print(f'Your original sentence is :{result}')

def display():
    print("---- Welcome to secret code generator ----")
    print("1) Encode ")
    print("2) Decode ")
    print("3) Exit")

while True:
    display()

    user_choice = input("Please enter 1 , 2 or 3 : ")
    if user_choice == '1':
        clear()
        sleep()
        sentence = input("Enter your sentence (only lowercase) : ")
        while True:
            try:
                secret_key = int(input("Enter your secret key : "))
                break
            except ValueError:
                print("Please enter a number!")
        s1 = Encode(secret_key,sentence)
        s1.get_sentence()
        input("Enter to cointinue..")
        clear()
    elif user_choice == '2':
        clear()
        sleep()
        sentence = input("Enter your sentence (only lowercase): ")
        while True:
            try:
                secret_key = int(input("Enter your secret key : "))
                break
            except ValueError:
                print('Please enter a number!')
        s2 = Decode(secret_key,sentence)
        s2.get_sentence()
        input("Enter to cointinue..")
        clear()
    elif user_choice == '3':
        print("closing program.......")
        break

    else:
        print("please enter 1 , 2 or 3")
        sleep()
        clear()