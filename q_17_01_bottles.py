"""
The 99 bottles of beer on the wall has been a fun tune for a long time. Create a program that asks the user how
many bottles of beer they have. From there, use a while loop to count down to zero with the program printing out:

99 bottles of beer on the wall, 99 bottles of beer. Take one down, pass it around, 98 bottles of beer on the wall.
98 bottles of beer on the wall, 98 bottles of beer. Take one down, pass it around, 97 bottles of beer on the wall.
    notice how 99 goes down to 98 in the same sentence

At zero bottles of beer, do not print the following (or something similar):

    0 bottles of beer on the wall, 0 bottles of beer. Take one down, pass it around, -1 bottles of beer on the wall.

    Instead, indicate that there is no more beer to pass around

Do the following once you have the previous code working:

    As the song is sung, print out when whole cases of beer are left (no partial cases).

    241 bottles of beer on the wall, 241 bottles of beer. Take one down, pass it around, 240 bottles of beer on the wall
        Hey, 240 bottles means you have 10 cases of beer left

    The previous two lines use 241 and 240 bottles as an example. However, it could have been 49 and 48 (2 cases)

    reminder hint
        if num%2 > 0
            print('odd')
    how could you use mod for cases?


Answer the following questions - note, this should take less than 10 minutes and the answers are worth points


Problem Statement:  What is the purpose of your program (answer below)?


Module Names:   If you have more than one module, what are the names of your modules (answer below)?


Programmer Input: What are the known variables that can be set by the
                  programmer (i.e., programmer does not have to ask the user)?
                  For each variable - what module is it set in?
                  (answer below)


User Input:  What input() variables do you need from the user in order for your
             program to perform necessary calculations and/or output?
             (answer below)

n/a


Process: What are the formulas your program will need to perform the decisions (if and or in) /
         calculations that are made based on the input variables (answer below)?
beer-=100



Output:     What is your program going to output (e.g., print() to screen)
            (answer below)?

        Hey, 240 bottles means you have 10 cases of beer left



When complete submit your .py file.

    100/24
    print(beer1)
    print('Hey,'beer1 'beer1 means you have'  'cases of beer left')
    beer%cases=cases
else:
    (beer2==0)
    print('There are no more beers to pass around womp womp')
beer1-=100
Write your code below the comments
98 bottles of beer on the wall, 98 bottles of beer. Take one down, pass it around, 97 bottles of beer on the wall.
"""

beer=100

while (beer>0):
        print(beer,'bottles of beer on the wall,', beer, 'bottles of beer.',end="")
        beer-=1
        print('Take one down,pass it around,', beer, 'bottles of beer on the wall.')
        if (beer%24 == 0):
            cases = beer/24
            print('Hey,', beer, 'beer means you have', (int(cases)), 'cases of beer left')
        else:
            print('Take one down,pass it around,', beer, 'bottles of beer on the wall.')
print('There are no more beers to pass around womp womp')
