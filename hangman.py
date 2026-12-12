# Import statements: DO NOT delete these! DO NOT write code above this!
from random import randrange
from string import *

# -----------------------------------
# Helper code
# (you don't need to understand this helper code)
# Import hangman words

WORDLIST_FILENAME = "words.txt"

def load_words():
    """
    Returns a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    """
    print ("Loading word list from file...")
    # inFile: file
    inFile = open(WORDLIST_FILENAME, 'r')
    # line: string
    line = inFile.readline()
    # wordlist: list of strings
    wordlist = line.split()
    print("  ", len(wordlist), "words loaded.")
    print('Enter play_hangman() to play a game of hangman!')
    return wordlist

# actually load the dictionary of words and point to it with 
# the words_dict variable so that it can be accessed from anywhere
# in the program
words_dict = load_words()


# Run get_word() within your program to generate a random secret word
# by using a line like this within your program:
# secret_word = get_word()

def get_word():
    """
    Returns a random word from the word list
    """
    word=words_dict[randrange(0,len(words_dict))]
    return word

# end of helper code
# -----------------------------------


# CONSTANTS
MAX_GUESSES = 6

# GLOBAL VARIABLES 
secret_word = 'claptrap' 
letters_guessed = []

# From part 3b:
def word_guessed():
    '''
    letter -> boolean
    Returns True if the player has successfully guessed the word,
    and False otherwise.

    >>> letters_guessed = ['e', 'i', 'k', 'p', 'r', 's']
    >>> word_guessed()
    False
    >>> letters_guessed = ['e', 'i', 'q', 't', 'r', 'p', 'n']
    >>> word_guessed()
    False
    >>> while len(letters_guessed) > 0:
    ...   letters_guessed.pop()
    >>> for letter in ['c', 'l', 'a', 'p', 't', 'r']:
    ...   letters_guessed.append(letter)
    >>> word_guessed()
    True
    '''
    global secret_word
    global letters_guessed
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True        

def print_guessed():
    '''
    None -> string
    Prints out the characters you have guessed in the secret word so far
    
    >>> while len(letters_guessed) > 0:
    ...    letters_guessed.pop()
    >>> print_guessed()
    '________'
    >>> for letters in ['c', 'a', 'p']:
    ...    letters_guessed.append(letter)
    >>> print_guessed()
    'c-ap--ap'
    >>> for letter in ['l', 't', 'r']:
    ...    letters_guessed.append(letter)
    >>> print_guessed()
    'claptrap'
    '''
    
    secret_word = 'claptrap'
    >>> letters_guessed = []
    >>> print_guessed()
    '--------'
    >>> letters_guessed = ['c', 'a', 'p']
    >>> print_guessed()
    'c-ap--ap'
    >>> letters_guessed = ['a', 'l', 'm', 'c', 'e', 't', 'r', 'p', 'n']
    >>> print_guessed()
    'claptrap'
    '''
    global secret_word
    global letters_guessed
    character_list = []
    for i in secret_word:
        if i in letters_guessed:
            character_list.append(i)
        else:
            character_list.append('-')
    return "".join(character_list)        

def play_hangman():
#Pseudocode Problem 6
#Continually loop while the game is still going
#Need to print how many guesses are left and what the word looks like with the guesses
#make sure the letter guessed becomes lowercase 
#check to see if it was already guessed 
#if it has tell reader it was, if it has not been add the letter to letters_guessed and see if it is in secret_word
#if the letter is in secret_word, we will tell the gameplayer good guess, if it is not in secret_word tell gameplayer that it is wrong and add it to mistake_made
#see if the player won or ran out of guesses
    # Actually play the hangman game
    global secret_word
    global letters_guessed
    #Problem 7 Option 1
    #get_word() this should open words.txt which will read all of the words in the list and uses random.choice() to pick a word and assign it to secret_word so each game switches words and it does not just have you guess 'claptrap'
    secret_word = get_word()
    # Put the mistakes_made variable here, since you'll only use it in this function
    mistakes_made = 0
    while not word_guessed() and mistakes_made < MAX_GUESSES:
        print(MAX_GUESSES - mistakes_made, "amount of guesses left")
        print(print_guessed())
        guess = input("Guess a letter:").lower()
        if guess in letters_guessed:
            print("Letter already guessed")
        else:
            letters_guessed.append(guess)
            if guess in secret_word:
                print("Good Guess")
            else:
                print("Letter is not the word")
                mistakes_made += 1
        if word_guessed():
            print("You won the game the word was", secret_word)
        else:
            print("You ran out of guesses. The word was", secret_word)
    
    #PROBLEM 2
    #Using len letters quessed would count every letter we guessed right and wrong, but mistakes made should only count wrong guesses not in the secret word without right guesses 
    #PROBLEM 4 
    #list1 = ['H', 'e', 'a', 'r']
    #string1 = "".join(list1)
    #string1 = string1.lower()
    # Update secret_word. Don't uncomment this line until you get to Step 8.
    # secret_word  = get_word()
    return None
