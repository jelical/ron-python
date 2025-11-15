word = input("please enter your word: ")

if word[0] == word[-1]:
    word = word[:len(word)]

print(word)
