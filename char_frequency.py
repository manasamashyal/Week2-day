text = input("Enter a string: ")
text = text.replace(" "," ")
for char in text:
    print(char, ":", text.count(char))



