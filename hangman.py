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
    print "Loading word list from file..."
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

    >>> letters_guessed = ['a', 'l', 'm', 'c', 'e', 't', 'r', 'p', 'n']
    >>> word_guessed()
    True
    >>> letters_guessed = ['e', 'l', 'q', 't', 'r', 'p', 'n']
    >>> word_guessed()
    False
    '''
    global secret_word
    global letters_guessed
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True        


def print_guessed():
    '''
    () -> string
    Prints out the characters you have guessed in the secret word so far

    >>> secret_word = 'alani'
    >>> letters_guessed = []
    >>> print_guessed()
    '_____'
    >>> letters_guessed = ['a', 'e', 'z']
    >>> print_guessed()
    'a_a__'
    >>> letters_guessed = ['a', 'l', 'n', 'i']
    >>> print_guessed()
    'alani'
    >>> secret_word = 'claptrap'
    >>> letters_guessed = []
    >>> print_guessed()
    '________'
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
            character_list.append('_')
    return "".join(character_list)        
    
    ####### YOUR CODE HERE ######
    pass # This tells your code to skip this function; delete it when you
         # start working on this function

def play_hangman():
    # Actually play the hangman game
    global secret_word
    global letters_guessed
    # Put the mistakes_made variable here, since you'll only use it in this function
    mistakes_made = 0
    #PROBLEM 2
    #Using len letters quessed would count every letter we guessed right and wrong, but mistakes made should only count wrong guesses not in the secret word without right guesses 
    #PROBLEM 4 
    #list1 = ['H', 'e', 'a', 'r']
    #string1 = "".join(list1)
    #string1 = string1.lower()
    # Update secret_word. Don't uncomment this line until you get to Step 8.
    # secret_word  = get_word()

    ####### YOUR CODE HERE ######
    return None
