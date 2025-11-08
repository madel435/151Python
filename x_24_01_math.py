"""
Overview - Calculators are created around computer functions. More so, a person punches in some numbers,
a function is called which does the calculations and then sends the answer back to the user. To this end,
you are going to create a simple calculator (for the most part) that calls functions that will perform
calculations and return something to the statement that called the function.

Use the following requirements (and some helpful directions) to create your calculator:

   1. Ask the user if they want to add, subtract, multiply, or divide.
       - Based on their answer, call the appropriate function and print what was returned.
           - The two numbers provided (see below) by the user are to be in the print statement
             (e.g., 6 * 3 = 18 or 10 - 7 = 3)

   2. At a minimum your program should contain the following functions

       add: returns the sum of two numbers
       subtract: returns the difference of two numbers
       multiply: returns the product of two numbers
       divide: returns the quotient of two numbers
       get_user_numbers: returns two numbers as obtained from the user

       freebie - if needed, watch the supplemental video on how to use these functions
                    - class 24 - Functions Lecture Videos > 04 review of freebie code...

       def get_nums():                     # get two nums from the user and return them in a list
           nums = []
           nums.append(int(input('num1 ')))
           nums.append(int(input('num2 ')))
           return nums


       def print_nums(num_list_parameter):  # numList_parameter will contain the two numbers the user provided
           print(num_list_parameter[0])
           print(num_list_parameter[1])
           return


       num_list = get_nums()                 # call get_nums() and have a list containing 2 nums returned
       print_nums(num_list)                  # call print_nums(numList) and pass it the numList

   Note**
       - All math must be performed in its own function.
       - No printing allowed in a function
       - Only the get_user_numbers function and the original choice question (i.e., add, sub, mult, div?)
         are allowed to use input()
       - Only one print after calculations are made - e.g., if they choose add then only print the addition
         of two numbers.

   Program interaction for the user should be something similar to the following:

       Program asks: Enter 1 to add, 2 to subtract, 3 to multiply, 4 to divide
           user enters 1
       Program asks: num1
           user enters 12
       Program asks: num2
           user enters 5
       Program prints: 17      # note 17 is the easy way, printing 12 + 5 = 17 is more challenging but not required
"""
do=int(input('Add (1), Subtract(2),Divide(3),Multiply(4)'))
def get_nums():  # get two nums from the user and return them in a list
    nums = []
    nums.append(int(input('num1 ')))
    nums.append(int(input('num2 ')))
    return nums

def print_nums(num_list_parameter):  # numList_parameter will contain the two numbers the user provided
    print(num_list_parameter[0])
    print(num_list_parameter[1])
    return
def add(first,second):
    sum = first + second
    return sum

def multiply(first,second):
    product = first + second
    return product
def subtract(first,second):
    total = first + second
    return total

def divide(first,second):
    total_divide = first + second
    return total_divide

num_list = get_nums()
print_nums(num_list)

if do==1:
    sum = add(num_list[0], num_list[1])
    print('Answer is:', sum)
elif do==2:
   subtract1=subtract(num_list[0], num_list[1])
   print('Answer is:', subtract1)
elif do==3:
    divide1 = divide(num_list[0], num_list[1])
    print('Answer is:',divide1)
elif do==4:
    product=multiply(num_list[0], num_list[1])
    print('Answer is:',product)
else:
    print('Have a Good Day!')


