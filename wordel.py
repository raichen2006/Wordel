import string
import random
import msvcrt
import sys
import time


# literal of all lowercase letters a-z plus backspace and enter 
LETTERS = string.ascii_lowercase + "\b" + "\r" 


with open("words.txt") as f:
    WORD_BANK = list(w.strip() for w in f) # set of all "real" 5-letter words 


"""
Prints character, with a delay of 0.05 seconds afterward.
"""
def print_char_one_by_one(char : chr):
    print(char, end="")
    time.sleep(0.05)


"""
Prints (capitalized) and returns the only letter the player is allowed to enter at a time.
"""
def prompt_for_letter():
    letter = msvcrt.getch().decode() # reads char instantly
    while letter not in LETTERS: # only proceeds if letter is entered
        letter = msvcrt.getch().decode()
    if letter != "\b" and letter != "\r": 
        print(letter.upper() + " ", end="") # only prints letter entered capitalized if a letter
    return letter


"""
Flashes letters in word guess red. Used to indicate if word is not real or was already guessed.
"""
def flash_letters_red(word_guess : str):
    sys.stdout.write("\b \b" * 10) # delets letters
    sys.stdout.flush()
    for letter in word_guess: # reprints letters in red
        print(f"\033[31m{letter.upper()}\033[0m", end=" ")
    time.sleep(0.1) 
    sys.stdout.write("\b \b" * 10) # deletes letters
    sys.stdout.flush()

    for letter in word_guess: # reprints letters in orignial white
        print(letter.upper(), end=" ")
    time.sleep(0.05)


"""
Returns ANSI escape code corresponding to colour representing correctness of letter and its placement
in the word, and decrements its frequency in the word's letters' frequencies dictionary accordingly 
so the colour frequency is the same.
(Green = In word and correct place, Yellow = In word and wrong place, Gray = Not in word)
"""
def get_letter_colour(word : str, letter : chr, letter_place : int, letters_freq_dict : dict):
    if word[letter_place - 1] == letter: # letter is in word and correct place
        letters_freq_dict[letter] -= 1 # decrements letter frequency in dictionary 
        return "32m" # code for green
    if letter in word and letters_freq_dict[letter] > 0: # letter is in word but in wrong place   
        letters_freq_dict[letter] -= 1 # decrements letter frequency in dictionary 
        return "33m" # code for yellow
    return "90m" # code for gray; letter is not in word


if __name__ == "__main__":
    # prints start message each character at a time
    print_char_one_by_one('W')
    print_char_one_by_one('e')
    print_char_one_by_one('l')
    print_char_one_by_one('c')
    print_char_one_by_one('o')
    print_char_one_by_one('m')
    print_char_one_by_one('e')
    print_char_one_by_one(' ')
    print_char_one_by_one('t')
    print_char_one_by_one('o')
    print_char_one_by_one(' ')
    print_char_one_by_one('Y')
    print_char_one_by_one('o')
    print_char_one_by_one('r')
    print_char_one_by_one('k')
    print_char_one_by_one(' ')
    print_char_one_by_one('T')
    print_char_one_by_one('i')
    print_char_one_by_one('m')
    print_char_one_by_one('e')
    print_char_one_by_one('s')
    print_char_one_by_one(' ')
    print_char_one_by_one('W')
    print_char_one_by_one('o')
    print_char_one_by_one('r')
    print_char_one_by_one('d')
    print_char_one_by_one('e')
    print_char_one_by_one('l')
    print_char_one_by_one('!')
    print_char_one_by_one(' ')
    time.sleep(1)
    print_char_one_by_one('(')
    print_char_one_by_one('D')
    print_char_one_by_one('e')
    print_char_one_by_one('f')
    print_char_one_by_one('i')
    print_char_one_by_one('n')
    print_char_one_by_one('i')
    print_char_one_by_one('t')
    print_char_one_by_one('e')
    print_char_one_by_one('l')
    print_char_one_by_one('y')
    print_char_one_by_one(' ')
    print_char_one_by_one('n')
    print_char_one_by_one('o')
    print_char_one_by_one('t')
    print_char_one_by_one(' ')
    print_char_one_by_one('l')
    print_char_one_by_one('i')
    print_char_one_by_one('k')
    print_char_one_by_one('e')
    print_char_one_by_one(' ')
    print_char_one_by_one('W')
    print_char_one_by_one('o')
    print_char_one_by_one('r')
    print_char_one_by_one('d')
    print_char_one_by_one('l')
    print_char_one_by_one('e')
    print_char_one_by_one(')')
    time.sleep(1.2)
    print()
    print_char_one_by_one('Y')
    print_char_one_by_one('o')
    print_char_one_by_one('u')
    print_char_one_by_one(' ')
    print_char_one_by_one('w')
    print_char_one_by_one('i')
    print_char_one_by_one('l')
    print_char_one_by_one('l')
    print_char_one_by_one(' ')
    print_char_one_by_one('h')
    print_char_one_by_one('a')
    print_char_one_by_one('v')
    print_char_one_by_one('e')
    print_char_one_by_one(' ')
    print_char_one_by_one('6')
    print_char_one_by_one(' ')
    print_char_one_by_one('a')
    print_char_one_by_one('t')
    print_char_one_by_one('t')
    print_char_one_by_one('e')
    print_char_one_by_one('m')
    print_char_one_by_one('p')
    print_char_one_by_one('t')
    print_char_one_by_one('s')
    print_char_one_by_one(' ')
    print_char_one_by_one('t')
    print_char_one_by_one('o')
    print_char_one_by_one(' ')
    print_char_one_by_one('g')
    print_char_one_by_one('u')
    print_char_one_by_one('e')
    print_char_one_by_one('s')
    print_char_one_by_one('s')
    print_char_one_by_one(' ')
    print_char_one_by_one('a')
    print_char_one_by_one(' ')
    print_char_one_by_one('5')
    print_char_one_by_one('-')
    print_char_one_by_one('l')
    print_char_one_by_one('e')
    print_char_one_by_one('t')
    print_char_one_by_one('t')
    print_char_one_by_one('e')
    print_char_one_by_one('r')
    print_char_one_by_one(' ')
    print_char_one_by_one('w')
    print_char_one_by_one('o')
    print_char_one_by_one('r')
    print_char_one_by_one('d')
    print_char_one_by_one('.')
    print_char_one_by_one(' ')
    time.sleep(1)
    print_char_one_by_one('G')
    print_char_one_by_one('o')
    print_char_one_by_one('o')
    print_char_one_by_one('d')
    print_char_one_by_one(' ')
    print_char_one_by_one('l')
    print_char_one_by_one('u')
    print_char_one_by_one('c')
    print_char_one_by_one('k')
    print_char_one_by_one('!')
    time.sleep(1.2)
    print()

    while True: # repeats games with different words until backspace is pressed as prompted 
        word = random.choice(WORD_BANK) # chooses random word from word bank to be the word 
        attempts_remaining = 6 # player starts with 6 attempts for word
        word_correctly_guessed = False
        words_guessed = list() # stores each word guessed to prevent repeats
        
        # letters used in prior guesses entered as keys and their correctness colours as values
        letters_used = dict() 

        while attempts_remaining > 0 and not word_correctly_guessed: 
        # repeatedly allows player to guess word until 6 attempts used or word is correctly guessed
            print("\n_ _ _ _ _\r", end="")
            guess_entered = False
            letter_guesses = ["", "", "", "", ""] # to store letter guesses on each attempt

            # prints letters with those used in prior guess(es) in correctness colours
            print("\nLetters:", end=" ")
            for letter in "qwertyuiopasdfghjklzxcvbnm":
                if letter in letters_used:
                    print(f"\033[{letters_used[letter]}{letter.upper()}\033[0m", end=" ")
                else:
                    print(letter.upper(), end=" ")
            print(f"\nAttempts remaining: {attempts_remaining}", end="")
            print("\033[F\033[F", end="")

            # word's unique letters as keys and their frequency in word as values for each guess
            word_letters_and_freqs = dict() 
            for letter in word:
                if letter not in word_letters_and_freqs:
                    word_letters_and_freqs.update({letter: 1})
                else:
                    word_letters_and_freqs[letter] += 1

            is_word = False
            i = 0 # letter place index for current word guess
            while i < 6:
                if i < 5: # letter can only be entered if end of word hasn't been reached yet
                    letter_guess = prompt_for_letter()

                if letter_guess == "\b": 
                # if backspace is pressed, deletes current letter to return to prior letter place
                    if i > 0: # only deletes if there is at least one letter
                        sys.stdout.write("\b \b" * 2) 
                        sys.stdout.flush()
                        print("_\b", end="")
                        i -= 1
                else: # if a letter is typed or enter is pressed
                    if i < 5: # if not all 5 letter places are filled with guesses yet
                        if letter_guess != "\r": # only letter can be entered or backspace
                            letter_guesses[i] = letter_guess
                            i += 1
                    elif letter_guess != "\r": # if all 5 letter places are filled with guesses
                        letter_guess = msvcrt.getch().decode()
                        while letter_guess != "\r" and letter_guess != "\b": 
                        # only enter or backspace can be pressed at this moment
                            letter_guess = msvcrt.getch().decode() 
                    else: # if full 5-letter guess is entered
                        word_guess = letter_guesses[0] + letter_guesses[1] + letter_guesses[2]
                        word_guess += letter_guesses[3] + letter_guesses[4]
                        if word_guess not in WORD_BANK or word_guess in words_guessed:
                        # if 5 letters entered spell a word that's not real or was already guessed
                            flash_letters_red(word_guess)
                            flash_letters_red(word_guess)
                            if word_guess not in WORD_BANK: # if not a real word
                                print("\033[31m Not a real word!\033[0m", end="")
                            else: # if already guessed
                                print("\033[31m Already guessed!\033[0m", end="")
                            time.sleep(2)
                            sys.stdout.write("\b \b" * 17)
                            sys.stdout.flush()

                            letter_guess = msvcrt.getch().decode()
                            while letter_guess != "\r" and letter_guess != "\b":
                                letter_guess = msvcrt.getch().decode()
                        else: # if 5 letters entered spell a real word
                            words_guessed.append(word_guess) # so word can't be guessed again
                            i += 1                    

            attempts_remaining -= 1
            letter_colours = ["", "", "", "", ""] # to store correctness colour codes for letters

            for i in range(5): # assigns letters colours based on correctness and placement in word
                letter_colours[i] = get_letter_colour(word, letter_guesses[i], i + 1, word_letters_and_freqs)
                if letter_colours[i] == "32m" and i > 0 and i < 4: 
                # removes falsely yellow letters before correct letter if any exist
                    for j in range(i + 1):
                        if letter_colours[j] == "33m":
                            letter_colours[j] = "90m"

            for i in range(5): # adds letters used with corresponding correctness colours' codes
                letter = letter_guesses[i]
                if letter in letters_used: # if letter was used before
                    curr_incorrect = int(letter_colours[i][0]) + int(letter_colours[i][1])
                    prev_incorrect = int(letters_used[letter][0]) + int(letters_used[letter][1])
                    if curr_incorrect < prev_incorrect: 
                    # changes colour to that representing player's highest correctness for letter
                        letters_used[letter] = letter_colours[i]
                else: # adds letter to dictionary if it hasn't been used before 
                    letters_used[letter] = letter_colours[i]

            print("\r", end="")
            for i in range(5): # reprints letters in correctness colours
                time.sleep(0.33)
                print(f"\033[{letter_colours[i]}{letter_guesses[i].upper()}\033[0m", end=" ")
            time.sleep(0.33)

            if letter_colours == ["32m", "32m", "32m", "32m", "32m"]:
                word_correctly_guessed = True # word is correct if all letters are green
            print("\n\033[K\033[F\033[F") # goes to next word guess line on screen

        print("\n\n\033[K\033[F") # clears list of letters and attempts remaining on screen
        time.sleep(1)
        if word_correctly_guessed: # if word was correctly guessed
            print_char_one_by_one('Y')
            print_char_one_by_one('o')
            print_char_one_by_one('u')
            print_char_one_by_one(' ')
            print_char_one_by_one('g')
            print_char_one_by_one('o')
            print_char_one_by_one('t')
            print_char_one_by_one(' ')
            print_char_one_by_one('t')
            print_char_one_by_one('h')
            print_char_one_by_one('e')
            print_char_one_by_one(' ')
            print_char_one_by_one('w')
            print_char_one_by_one('o')
            print_char_one_by_one('r')
            print_char_one_by_one('d')
            print_char_one_by_one('!')
            for i in range(3):
                print_char_one_by_one('🎉')
                time.sleep(0.4)
                sys.stdout.write("\b \b" * 2)
                sys.stdout.flush()
            print_char_one_by_one('🎉')
        else: # prints word if it was not correctly guessed after 6 attempts used
            print_char_one_by_one('T')
            print_char_one_by_one('h')
            print_char_one_by_one('e')
            print_char_one_by_one(' ')
            print_char_one_by_one('w')
            print_char_one_by_one('o')
            print_char_one_by_one('r')
            print_char_one_by_one('d')
            print_char_one_by_one(' ')
            print_char_one_by_one('w')
            print_char_one_by_one('a')
            print_char_one_by_one('s')
            print_char_one_by_one(':')
            print_char_one_by_one(' ')
            for i in range(5):
                print_char_one_by_one(word[i])

        time.sleep(1.5)
        print()
        print_char_one_by_one('P')
        print_char_one_by_one('r')
        print_char_one_by_one('e')
        print_char_one_by_one('s')
        print_char_one_by_one('s')
        print_char_one_by_one(' ')
        print_char_one_by_one('e')
        print_char_one_by_one('n')
        print_char_one_by_one('t')
        print_char_one_by_one('e')
        print_char_one_by_one('r')
        print_char_one_by_one(' ')
        print_char_one_by_one('t')
        print_char_one_by_one('o')
        print_char_one_by_one(' ')
        print_char_one_by_one('g')
        print_char_one_by_one('u')
        print_char_one_by_one('e')
        print_char_one_by_one('s')
        print_char_one_by_one('s')
        print_char_one_by_one(' ')
        print_char_one_by_one('a')
        print_char_one_by_one('n')
        print_char_one_by_one('o')
        print_char_one_by_one('t')
        print_char_one_by_one('h')
        print_char_one_by_one('e')
        print_char_one_by_one('r')
        print_char_one_by_one(' ')
        print_char_one_by_one('w')
        print_char_one_by_one('o')
        print_char_one_by_one('r')
        print_char_one_by_one('d')
        print_char_one_by_one(',')
        print_char_one_by_one(' ')
        print_char_one_by_one('o')
        print_char_one_by_one('r')
        print_char_one_by_one(' ')
        print_char_one_by_one('b')
        print_char_one_by_one('a')
        print_char_one_by_one('c')
        print_char_one_by_one('k')
        print_char_one_by_one('s')
        print_char_one_by_one('p')
        print_char_one_by_one('a')
        print_char_one_by_one('c')
        print_char_one_by_one('e')
        print_char_one_by_one(' ')
        print_char_one_by_one('t')
        print_char_one_by_one('o')
        print_char_one_by_one(' ')
        print_char_one_by_one('q')
        print_char_one_by_one('u')
        print_char_one_by_one('i')
        print_char_one_by_one('t')
        print_char_one_by_one('.')
        print("", end="", flush=True)
        again_or_quit = msvcrt.getch().decode() # reads enter to play again or backspace to quit
        while again_or_quit != "\r" and again_or_quit != "\b": 
            again_or_quit = msvcrt.getch().decode() 
            
        if again_or_quit == "\r": # if enter was pressed
            print("\n________________________________________________________")
            continue
        else: # if backspace was pressed
            sys.exit(0)