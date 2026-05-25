#capture information for user1
name1=input("enter first users's name")
age1=int(input("enter first user's age"))
height1=float(input("enter first user's height"))

print()

#capture information for user2
name2=input("enter second user's name")
age2=int(input("enter second user;s age"))
height2=float(input("enter second user's height"))

print()

#display user information
print(F"{name1} is {age1} years old and {height1} is cm tall")
print(F"{name2} is {age2} years old and {height2} is cm tall")

print()

#calculate and display total combined height
total_height=height1+height2
print(F"total height combined is {total_height} in cm")