import random
a="stone,paper or cissor game👋👋"
print(a)
print("let's started")
#choices
choices=("stone","scissor","paper")
#user choice
while True:
  user=input("enter your choice(stone,paper,scissor): ").lower()
#computer choice
  computer=random.choice(choices)
  print("computer choice: ",computer)

  if computer == user:
     print("It's tie game restarting")
     continue
  elif(user=="paper" and computer=="stone")or \
     (user=="scissor" and computer=="paper")or \
     (user=="stone" and computer=="scissor"):
        print("you win🥳🥳")
  elif user in choices:
       print("computer win")
  else:
    print("invalid input")
    continue