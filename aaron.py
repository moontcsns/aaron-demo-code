answer1 = input(" hi")
if answer1 != " hi":
    quit()
answer2 = input(" Hi, how are you doing!")
if answer2 != " good, how are you?":
    quit()
print(answer1.capitalize())
answer3 = input(" I'M DOING FINE WHAT SHALL WE TALK ABOUT?")
if answer3 != " idk" and answer3 != " I dont know":
    quit()
answer4 = input(" well we could talk about cars or planes, you pick")
if answer4 == " cars":
    print("cars have four weels!")
elif answer4 == " planes":
    print("planes have two weels!")
answer5 = input(" how many weels do planes have?")
if answer5 == " 2 weels":
    print("you got it right!")
else:
    print("you got it wrong so u R dumb and stupid")