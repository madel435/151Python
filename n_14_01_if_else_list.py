"""
   A manager of a ball team would like you to develop a program that can help them calculate player wages based on
   their yearly batting averages over the past two years (two separate averages). Depending on their overall
   average, their wages can go up or down or stay the same. The manager would like the program to ask for the two
   averages (0-1000), then calculate their raise based on their two year average. Currently, every player makes
   $100,000. Their raises will be based on the following overall averages:

           200 and above   10% increase in pay (e.g., salary * 1.1)
           150 – 199   no change
           100 – 149   10% decrease in pay (e.g., salary * .9)
           0 – 99   20% decrease in pay (e.g., salary * .8)


   As a proof of concept, the manager would like to ask the user for the averages for one player
   for two years (one at a time). It is recommended that you use a list for these two numbers but a list is
   not required. In addition, the manager would like to know their two-year average and their new pay rate
   (e.g., Batting average is 185 and making $100,000).

   If you choose to use a list for the averages, don't forget about how to use lists. If you start with a list with
   two items in it (i.e., averages=[0, 0]), then you can use the index number to insert items into the list based on
   the index (i.e., list[2] = foo). You can also append a list if you need to make the list bigger
   (e.g., list.append(foo)).

    Finally - your if statements are only allowed to have one condition to compere i.e., if (cost > 23):
            - you are not allowed to use an operator chaining approach such as if (20 < cost > 50):
            - you are not allowed to use logical operators to detect ranges (i.e., if ((cost > 20) AND (cost < 50))
            - if you don't know operator chaining or logical operators are, that is okay. We learn about them later

Answer the following questions - note, this should take less than 10 minutes and the answers are worth points


Problem Statement:  What is the purpose of your program (answer below)?
To build a program to calculate wages

Module Names:   If you have more than one module, what are the names of your modules (answer below)?
Only one module is needed

Programmer Input: What are the known variables that can be set by the
                  programmer (i.e., programmer does not have to ask the user)?
                  For each variable - what module is it set in?
                  (answer below)
200 and above   10% increase in pay (e.g., salary * 1.1)
           150 – 199   no change
           100 – 149   10% decrease in pay (e.g., salary * .9)
           0 – 99   20% decrease in pay (e.g., salary * .8)

User Input:  What input() variables do you need from the user in order for your
             program to perform necessary calculations and/or output?
             (answer below)
Need the two averages
current salary


Process: What are the formulas your program will need to perform the
         calculations that are made based on the input variables (answer below)?
average/len()=
 salary * 1.1
e.g., salary * .9
 salary * .8)
Output:     What is your program going to output (e.g., print() to screen)
            (answer below)?
The wages

if (average = )
    print( salary * 1.1)

200 and above   10% increase in pay (e.g., salary * 1.1)
           150 – 199   no change
           100 – 149   10% decrease in pay (e.g., salary * .9)
           0 – 99   20% decrease in pay (e.g., salary * .8)

"""
salary=int(input('current salary?'))
first_average=int(input('first average'))
second_average= int(input('second average'))
average=[first_average,second_average]
average_1=sum(average)/len(average)
print(average_1)
new_salary=0
if (average_1<99):
    new_salary=salary * .8
elif (average_1<149):
    new_salary=salary * .9
elif (average_1<199):
    new_salary=salary
else:
    new_salary=salary * 1.1

print('Batting average is', average_1, 'and making $', new_salary)
#   When you are ready to turn you work in to blackboard, run your program.
#       - When you program asks for the 2 averages, provide the numbers 150 & 250 (one at a time)
#       - Take a screenshot of your running code
#       - Submit your .py file (not zipped) and the screen shot of your running code.


