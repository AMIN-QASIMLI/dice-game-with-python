from random import randint

dice_1="\n ---------\n|         |\n|    *    |\n|         |\n ---------"
dice_2="\n ---------\n|   *     |\n|         |\n|     *   |\n ---------"
dice_3="\n ---------\n|   *     |\n|    *    |\n|     *   |\n ---------"
dice_4="\n ---------\n|  *   *  |\n|         |\n|  *   *  |\n ---------"
dice_5="\n ---------\n|  *   *  |\n|    *    |\n|  *   *  |\n ---------"
dice_6="\n ---------\n|  *   *  |\n|  *   *  |\n|  *   *  |\n ---------"

"""Player Names"""
p1_name="p1"
p2_name="p2"

"Player Points"
p1_points=0
p2_points=0

"""Function for inputing names"""
def ask_name():
    global p1_name, p2_name
    p1_name=input("Please enter player1's name: ")
    p2_name=input("Please enter player2's name: ")
    print("\n",50*"-","\n")

"""Function for calculate average of points"""
def average(l):
    sum=0
    for i in l:sum+=i
    return sum/len(l)

"""Function for throving dices for each players"""
def throve_dices():
    throves=0
    dices=[]
    while throves!=5:
        throves+=1
        dice=randint(1,6)
        dices.append(dice)
        if dice==1:print(dice_1)
        elif dice==2:print(dice_2)
        elif dice==3:print(dice_3)
        elif dice==4:print(dice_4)
        elif dice==5:print(dice_5)
        elif dice==6:print(dice_6)
    print("\n",50*"-","\n")
    return average(dices)

"""Function for throving dices for each players"""
def throve_dices_for_each_players():
    global p1_points, p2_points
    print(f"{p1_name}'s dices:")
    p1_points=throve_dices()
    print(f"{p2_name}'s dices:")
    p2_points=throve_dices()

"""Function for showing points"""
def show_points():
    print(f"{p1_name}'s points: {p1_points}")
    print(f"{p2_name}'s points: {p2_points}")
    print("\n",50*"-","\n")

"""Function for choosing winner"""
def chose_winner():
    if p1_points>p2_points:
        print(f"{p1_name} is winner!")
    elif p1_points==p2_points:
        print("Draw!")
    else:
        print(f"{p2_name} is winner!")
    print("\n",50*"-","\n")

"""Main function"""
def main():
    ask_name()
    throve_dices_for_each_players()
    show_points()
    chose_winner()

"""When start"""
main()
