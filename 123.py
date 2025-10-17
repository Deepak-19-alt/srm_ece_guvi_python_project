text=input("enter a string")
reversed_text =""
for i in  text:
    reversed_text = i+ reversed_text
print("reversed text: " , reversed_text)
if(text == reversed_text):
    print("pallindrome")
else:
    print("not pallindrom")


