decision1 = input ("You have your championship soccer game today do you want to wake up and be on time, or snooze and be late?")
if decision1 == "wake up":
    print ("Ok you woke up got dressed and are on your way to the game")
    position1 = input ("You arrived, your coach asked if you wanted to start at striker (more goals) or winger? (more passes and dribbling)")
    if position1 == "winger":
        decisionw = input ("you chose winger, the game goes on, and as the final minutes near at 0-0, you are outside the box, would you like do go 1v1 with the defender? or pass to the striker? ")
        if decisionw == "dribble" or decisionw == "1v1":
            print ("you dribble and your defender falls over, YOU SHOOT, and it hits the crossbar because you were unbalanced off the dribble so the game ends in a tie :(")
        elif decisionw == "pass":
            print ("You pass to the striker, AND HE SCORES AND YOU WIN THE GAME")
        else:
            print ("Please choose pass or dribble")
    elif position1 == "striker":
        decisionst=input ("You chose striker, its late in the game and there is one defender left on the way to the goal, would you like to attempt a somewhat difficult shot around the defender? or try to beat him with a dribble?")
        if decisionst == "shoot" or decisionst == "shot":
            print ("You shoot a curling ball towards the top right corner... AND ITS OFF THE POST AND IN AND YOU WIN THE GAME INCREDIBLY")
        elif decisionst == "dribble":
            print ("You dribble the defender out of the way and shoot a powershot to the bottom left, BUT ITS SAVED AND THE GAME ENDS IN A TIE")
        else:
            print ("please choose shoot or dribble")
elif decision1 == "snooze" or decision1 == "late":
    hiddendec1 = input("You are late and the coach subs you in, the final minutes nearing, its a neck and neck high scoring 3-3 game, you get a through ball, will you shoot, delay? or do a huss?")
    if hiddendec1 == "Shoot":
        print("You shoot a power shot at the top left corner and in AND WHAT FINISH THAT IS TO SEAL THE WIN WITH YOUR TEAMATES HYPING YOU UP AFTER YOUR INCREDIBLE GOAL")
    elif hiddendec1 == "delay":
        print ("You delayed... and you lost the ball in the process and the game ends in a tie and it is safe to say you shouldve kept sleeping instead of missing that oppurtunity")
    else:
        print ("You found a hidden huss huss huss ability within you, you see the first defender, but he stands no chance... HUSS HUSS HUSS, you make your way to the goalkeeper... and you do a rainbow flick over him... HUSS HUSS HUSS, and then YOU SCORE AND WIN THE GAME AND everyone starts chanting HUSS HUSS HUSS ")
else:
    print ("please choose snooze or wake up")
    



