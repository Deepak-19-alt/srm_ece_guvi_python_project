letter =input("enter a character: ")
if letter.isalpha():
    print("alphabet")
elif letter.isdigit():
    print("number")
elif(not letter . isalnum()):
    print("special character")
else:
    print("invalid")