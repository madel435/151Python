"""
A simplified dice game uses two 6-sided dice. Various bets can be placed based on the result of rolling the two dice.

We will only consider the following subset of bets:

    - The sum of the two dice (2 to 12)
    - Even versus Odd sum
    - Small (2-6) versus Large (7-12) sum
    - Doubles versus Non-doubles (whether both dice show the same number)
    - Special Bet: The sum is both odd and small (2-6), or The sum is both even and large (7-12).
        - note, you must implement an OR or AND statement to check if the sum met the conditions

Requirements:
    - Ask the user if they want to play. If they don't want to play, print: "Thank you, have a nice day!"
    - If the user does want to play:
        - Display the result (sum of the two dice) and all applicable outcomes based on the bets:
          - For example, if the sum is 5 and the dice show 2 and 3, your program should display:

            The dice rolled: 2 and 3
            The sum is: 5
            Pay odd
            Pay small (2-6)
            Pay non-doubles
            Special Bet: Pay for sum being odd and small




Answer the following questions - note, this should take less than 10 minutes and the answers are worth points


Problem Statement:  What is the purpose of your program (answer below)?
To play a dice game

Module Names:   If you have more than one module, what are the names of your modules (answer below)?
Just one module Random

Programmer Input: What are the known variables that can be set by the
                  programmer (i.e., programmer does not have to ask the user)?
                  For each variable - what module is it set in?
                  (answer below)


User Input:  What input() variables do you need from the user in order for your
             program to perform necessary calculations and/or output?
             (answer below)

y or n


Process: What are the formulas your program will need to perform the
         calculations that are made based on the input variables (answer below)?

sum(dices)

Output:     What is your program going to output (e.g., print() to screen)
            (answer below)?
            output is the following
The dice rolled: 2 and 3
            The sum is: 5
            Pay odd
            Pay small (2-6)
            Pay non-doubles
            Special Bet: Pay for sum being odd and small


                    print('Special Bet: Pay for sum being odd and small')
                else:
"""


import random
 # note, if the user does not want to play, they should not see this


play=(input('Do you want to play? y or n ' ))
if play=='y':
    # Roll two dice
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    dices=[dice1,dice2]
    dices1=sum(dices)
    print(f'The dice rolled: {dice1} and {dice2}')
    print(f'The sum is:',dices1)
    if (dices1 % 2) > 0:
        print('Pay odd')
    else:
        print('Pay even')

    if ((dices1)>=2)and((dices1)<=6):
        print('Pay small')
    else:
        print('Pay large')

    if (dices[0]==dices[1]):
        print('Pay Doubles')
    else:
        print('Pay Non-Doubles')

    if ((dices1 % 2) > 0)and((dices1)>=2)and(((dices1)<=6)):
        print('Pay for sum being odd and small')

    if ((dices1 % 2) == 0)and((dices1)>=2)and(((dices1)>6)):
        print('Pay for sum being even and small')



else:
    print("Thank you, have a nice day!")
