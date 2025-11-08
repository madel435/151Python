"""
Notice  - this is a two part lab. Since they are just practicing for loops there is no need for the pseudo-code
        - do the first part before trying the second part
     
        - no while loops allowed

Part 1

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

   For this part of the lab you will ask the user for a number then have a for loop use that number to
       print out multiples of that number up to 13 (the previous example used the number 5)
       note - you are not allowed to have more than 3 print statements in your for loop
       hint - this is similar to the while loop where we also created times tables
            - go back to the while loop lab and see how you made the tables
            - a good starting place is to see if you can print the numbers 1-13, then start adding other parts of the print
            - last hint: range is a good option

Part 2

This challenge is going to average numbers provided by the user using for loop[s] and a list
   Ask how many numbers they want to average
   Set up a for loop to obtain those numbers - and put them in a list (e.g., allNums = [])
     - this first loop populates the list
   Set up another for loop to sum those numbers - no sum function allowed
     - this second loop uses the populated list to loop through its elements
   Use the Sum to average those numbers - no average function allowed
   Provide the average
   hint - go back to the while loop challenge were you also calculated an average
        - don't forget about range
   hint for the process
     1 - ask for total nums
     2 - create an empty list like all_nums = [] which will be used to store nums
     3 - create a sum variable to store sum of all nums
     4 - create a for loop to put all nums into list using range
     5 - take all_nums (which is now updated with nums) and for loop through each
         of the entries which are added to sum in the loop
     6 - avg = sum/len(all_nums)

An example of the interaction with Part 2 is as follows:

   How many nums? 3
   Enter a number 2
   Enter a number 5
   Enter a number 8
   The average is  5
list_nums=input("How many nums?")
input("Enter a number")
allnums.append(addnum)
for single_score in scores:
    total+=single_score
    average= total/len(scores)
    print('Average is%d'% average)
# write your code below
# - no while loops allowed
sumvar=
allnums=[]
    for range(0,13)
    - create a sum variable to store sum of all nums
     4 - create a for loop to put all nums into list using range
     5 - take all_nums (which is now updated with nums) and for loop through each
         of the entries which are added to sum in the loop
     6 - avg = sum/len(all_nums)
"""
inputnum = int(input("Enter a number"))
mulnum = 0
for mulnum in range(0,14):
    output = inputnum * mulnum
    print(inputnum,'x',mulnum,'=',output)
    mulnum += 1

totalnum=int(input('Whats the total num being added'))
all_nums=[]
for i in range(totalnum):
    all_nums.append(int(input("enter a number")))
    print(all_nums)

total=0
for item in all_nums:
    total += item
    print(total)

avg = (total)/len(all_nums)
print(avg)
# your program should have 3 loops when done. One for the first part and two for the second part.