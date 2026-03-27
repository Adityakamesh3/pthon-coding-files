gyriffindor= 0 
slytherin = 0 
hufflepuff=0
ravenclaw= 0
print("welcome to hogwarts")
print(" answer the questions to be sorted into your house" )
answer1=str(input("are u brave? (yes/no)"))
if answer1== "yes":
      gryffindor=gyriffindor +1
elif answer1== "no":
      
answer2=str(input("would u describe urself as being patient? (yes/no)"))

if answer2== "yes":
      hufflepuff=hufflepuff +1
elif answer2 =="false":
      slytherin=slytherin+1
       
answer3=str(input("are u focused and studious? (yes/no)"))
if answer3== "yes":
 ravenclaw=ravenclaw +1
else:
 print("no pointsy")
    
 print("the points for gryffindor is ",gryffindor)
print("the points for slytherin is ",slytherin)
print("the points for hufflepuff is ",hufflepuff)
print("the points for ravenclaw is ",ravenclaw)
if gryffindor > slytherin and gryffindor > hufflepuff and gryffindor > ravenclaw:
    print("you are in gryffindor")
elif slytherin > gryffindor and slytherin > hufflepuff and slytherin > ravenclaw:
    print("you are in slytherin")
elif hufflepuff > gryffindor and hufflepuff > slytherin and hufflepuff > ravenclaw:
    print("you are in hufflepuff")
elif ravenclaw > gryffindor and ravenclaw > slytherin and ravenclaw > hufflepuff:
    print("you are in ravenclaw")
else:
    print("it's a tie! you can choose any house you like.")