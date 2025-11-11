import string

password=input("Enter your password:")

upper_case=any([1 if c in string.ascii_uppercase else 0 for c in password])
lower_case=any([1 if c in string.ascii_lowercase else 0 for c in password])
special=any([1 if c in string.punctuation else 0 for c in password])
digits=any([1 if c in string.digits else 0 for c in password])

characters=[upper_case,lower_case,special,digits]

length=len(password)

score=0
with open("common used password","r") as f:
    common = f.readlines()


if password in common:
    print("Password was found in common list. Score: 0/10")

else:
    print("Password was not found in common list.")

    if password[0].isupper():
       score+=1

    if length<8:
        score+=3
        print(score,"Weak password")

    elif length > 8 and any(c in string.punctuation for c in password):
         score+=8
         print(score,"Strong password")

print("Final Score:",score)


