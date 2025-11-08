"""
   Notice  - this is a multiple part lab. Since they are just practicing for loops
               there is no need for the 6 pseudocode questions

"""

"""
In the space directly below this commented section:
 - convert the following to a for loop
    - when converting, remove any unused / unnecessary variables

name= input("Enter your name: ")
x = 0
while(x < 5):
    print(name)
    x += 1
"""
name = input("Enter your name: ")
for x in range(4):
    print(name)



"""
In the space directly below this commented section:
 - use a for loop to print the contents (one at a time) of the fruits list
 - the use of range() is not allowed
 - the use of index numbers is not allowed (e.g., fruits[index])
"""

fruits = ['apple', 'orange', 'banana', 'cherry']
for fruit in fruits :
    print(f'{fruit}')






"""
In the space directly below this commented section:
 Use a for loop to:
 - Iterate through every number in the list to separate out even and odd numbers (hint: if). 
 - as you separate the odd and even numbers, put them into the odd or even list
 - use a for loop in combination with if else statements to accomplish this task
 - the use of range() is not allowed
 - the use of index numbers is not allowed (e.g., num_list[index])



"""

num_lists = [1, 2, 3, 4, 5, 6, 7, 100, 110, 21, 33, 32, 2, 4]
even_numbers = []
odd_numbers = []
# your for loop should go below
for num in num_lists:
    if (num % 2 == 0):
        even_numbers.append(num)
    else:
        odd_numbers.append(num)




# your for loop should be above these print statements
print('Even numbers', even_numbers)
print('Odd numbers', odd_numbers)



"""
In the space directly below this commented section:
 - using the even list you created in the previous challenge 
   calculate the sum of the even numbers using a for loop
 - using the sum() function (or any other function) is not allowed
 - the use of range() is not allowed
 - the use of index numbers is not allowed (e.g., even_numbers[index])
"""
sum_nums = 0
# your for loop should go below

for num in even_numbers:
    sum_nums += num

# your for loop should be above this print statement
print('The sum of even numbers', sum_nums)


"""
In the space directly below this commented section:
 - using the num_list provided above, find the largest number using 
   a for loop in combination with an if statement
 - using the max() function (or any other function) is not allowed
 - the use of range() is not allowed
 - the use of index numbers is not allowed (e.g., num_list[index])

"""


# your for loop should go below
highest_number = 0
for num in num_lists:
    if (num > highest_number):
        highest_number = num




# your for loop should be above this print statement
print('The highest number is', highest_number)



"""
In the space directly below this commented section:
 - using the num_list provided above, count the number of odd numbers in the num_list 
 - note, you are not allowed to use the len function
 - the use of range() is not allowed
 - the use of index numbers is not allowed (e.g., num_list[index])
"""

count = 0
# your for loop should go below
for odd in num_lists:
    if (odd % 2 > 0):
        count += 1




# your for loop should be above this print statement
print('The count of odd numbers in the list is', count)

