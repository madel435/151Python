"""
   Notice  - this is a two part lab. Since we are practicing loops, no pseudo-code will be written
           - do the first part before trying the second part which is a bonus

   Part 1 - worth 2 points (can work with each other if you choose)

   One of the first things we learn in grade school is some basic multiplication e.g.,

           5 x 0 = 0
           5 x 1 = 5
           5 x 2 = 10
           5 x 3 = 15
           5 x 4 = 20
           5 x 5 = 25
           5 x 6 = 30
           5 x 7 = 35
           5 x 8 = 40
           5 x 9 = 45
           5 x 10 = 50
           5 x 11 = 55
           5 x 12 = 60
           5 x 13 = 65

   For this part of the lab you will ask the user for a number then have a while loop use that number to
       print out multiples of that number up to 13 (the previous example used the number 5)
       note - you are not allowed to have more than 3 print statements in your while loop

   While loops         while condition (comparison) is true: start or continue loop
                           loop block
                           loop block
                           something inside of this loop block
                           must change the condition to false

                       xyz = 0
                       while xyz <= 10
                           print(xyz)
                           xyz += 1    # this will eventually change xyz to a number greater than 10

   Part 2 - worth 1 bonus point (must be done individually)

   This challenge is going to average numbers provided by the user using a while loop
       Ask how many numbers they want to average
       Obtain those numbers
       Average those numbers
       Provide the average

   An example of the interaction with Part 2 is as follows:

       How many nums? 3
       Enter a number 2
       Enter a number 5
       Enter a number 8
       The average is  5

   Part 2 - note - no collections allowed (i.e., list) and no functions allowed like .avg()

"""
num=int(input('Whats your number?'))
multi=0
while multi<=13:
    output = num * multi
    print(num,'x',multi,'=',output)
    multi+=1
