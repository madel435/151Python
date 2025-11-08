"""
   Notice  - this is a three part lab. Since they are just practicing for loops there is no need for the 6 questions
           - do the first two parts before trying the third part which is a bonus


   For all parts - Must use nested loops. All loops must loop more than once.
                 - can not use something like: print('*' * width)

   Part 1 - Simple square (1 point all or nothing):

           Ask the user for a number between 1-10. Use that number to create a square out of * (asterisks)

           example:
               Number? 3

               ***
               ***
               ***

           hint - don't forget about end=' '

   Part 2 - Rectangle (1 point all or nothing)

           Ask the user for a number between 1-10 to be used as the length of the rectangle.
           Ask the user for a number between 1-10 to be used as the height of the rectangle.
           Use those numbers to create a rectangle

           example:
               Length? 5
               Height? 3

               *****
               *****
               *****


   Part 3 - Rectangle or square that only has * (asterisks) around the borders  (1 bonus point all or nothing).
	  - Note, this must be done on your own.

           Ask the user for a number between 3-10 to be used as the length of the rectangle.
           Ask the user for a number between 3-10 to be used as the height of the rectangle.
           Use those numbers to create a rectangle

           example:
               Length? 6
               Height? 3

               ******
               *    *
               ******

When you are done with your program
    - take a screen shot of your running program
        - do not take a screen shot of your code: just the running program as seen in the console
    - submit this .py file and the screen shot. Make sure they are separate vs compressed into a single file.
    print('1 for square or' \n,  '2 for rectangle or', \n '3 for empty rectangle')

#   Part 3 - code
break== (height<3)or(height>10)
break (width<3)or(width>10)
height = int(input('whats your height? Has to be between 3-10'))
width=int(input('whats your width? Has to be between 3-10'))

for x in range(height):
        print('*',end='')
    for y in range(width):
        print('*', end='')

    width -=2

"""
#   Part 1 - code

num=int(input('whats your number? Has to be between 1-10'))
for x in range(num):
    for x in range(num):
        print('*', end='')
    print()

#   Part 2 - code
height = int(input('whats your height?'))
width = int(input('whats your width?'))
width-=1
for x in range(height):
    print('*', end='')
    for y in range(width):
        print('*', end='')
    print()

# Part 3 -code
height = int(input('whats your height? Has to be between 3-10'))
width=int(input('whats your width? Has to be between 3-10'))

for x in range(height):
        print('*',end='')
    for y in range(width):
        if 1st row
        print('*', end='')

    width -=2


