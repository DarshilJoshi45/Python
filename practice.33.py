#  write a program to count vowels, consonants, digits, words, and symbol in given list 

data = ['H', 'e', 'l', 'l', 'o', ' ', '1', '2', '3', '@', '#']

vowels = 0
consonants = 0
digits = 0
symbols = 0
words = 0

vowel_list = "aeiouAEIOU"

for item in data:
    if item.isalpha():          
        if item in vowel_list:
            vowels += 1
        else:
            consonants += 1

    elif item.isdigit():        
        digits += 1

    elif item == ' ':          
        words += 1

    else:                       
        symbols += 1

# add last word
words += 1

print("Vowels :", vowels)
print("Consonants :", consonants)
print("Digits :", digits)
print("Words :", words)
print("Symbols :", symbols)