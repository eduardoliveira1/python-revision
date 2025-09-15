#manipulação de strings

# Conte quantas vogais existem.
# Retorne o texto invertido.
# Verifique se o texto é um palíndromo.
from typing import List 

def invert_text(text:str):
    textLen:int = len(text)

    vogals:str = "aeiou"
    vogalsInText:int = 0

    for letter in text:
        if letter.lower() in vogals:
            vogalsInText += 1

    print(f"The quantity of vogals in the text is: {vogalsInText}")              

    textInverted = text[::-1]

    if textInverted == text:
        print(f"The text is a palindrome")
    else:
        print(f"The text isn't a palindrome")
    
    return textInverted

print(invert_text("Eduardo"))   #odraudE