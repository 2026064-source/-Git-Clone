# March 11 Thursday (computer programming1)
# topic: if statement + total

# height = int(input("Your height:"))
# total = 0
# if height >= 120:
#     print("play")
#     age =int(input("what is your age"))
#     if age > 18:
#         print("12 dollar")
#         total = 12
#     elif age > 12 and age < 18:
#         print("7 dollar")
#         total = 7
#     elif age<12:
#         print("5 dollar")
#         total = 5
#     picture = input("do you want your photo? Y or N: ")
#     if picture == "Y":
#         print("3 dollar")
#         total = total + 3
#     print (f"Your total is: {total}")
# else: 
#     print("can't play")

total = 0

pizza = input("what size: ")

if pizza == "s":
    print("$15")
    total = 15
elif pizza == "m":
    print("$20")
    total = 20
elif pizza == "l":
    print("$25")
    total = 25
cheese = input("do you want add cheese? Y or N")
if cheese =="Y":
    print("$1")
    total = 1

print(f"Your total is: {total}")

print("new changed clone")



