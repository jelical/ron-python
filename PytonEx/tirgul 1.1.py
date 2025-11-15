word = input("please enter your word: ")


if word[::-1] == word :
    word = word[:int(len(word/2))]

if word[0] == word[-1]:
    word = word[:len(word)]

print(word)
    
    
