"""
Notice  - this is a multiple part lab that becomes increasingly more difficult.
        - Since they are just practicing loops, there is no need for the 6 questions
        - do the first part before trying the second part
        - you can use one .py file (this one) or different ones for each part / subpart

For all parts - Must use loops or nested loops. All loops must loop more than once (no shortcut functions).

Part 1 - Factorial:

   The factorial function (symbol: !) says to multiply all whole numbers from our chosen number down to 1.
       Note - In python, the factorial symbol is not used to calculate the factorial of an integer.
                - to expand, 4! will not return 24. Using 4! will break your program.

   Examples or how one would calculate the factorial of a number on paper:

       4! = 4 × 3 × 2 × 1 = 24
       7! = 7 × 6 × 5 × 4 × 3 × 2 × 1 = 5040
       1! = 1

   Write a program that will provide the factorial for any positive integer provided by the user.
   After the porgram asks for a number and performs the factorial calculation, it should print something like:

       4! = 24


Part 2 - Fibonacci Sequence

   In mathematics, the Fibonacci numbers are the numbers in the following integer sequence, called the
   Fibonacci sequence, and characterized by the fact that every number after the first two numbers
   is the sum of the two preceding numbers  0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144...

   Part 2.A (this is getting tough)
       2.A.1 Write the code necessary to print the Fibonacci sequence from zero to 1000
               Note, the purpose is to print all the Fibonacci numbers between 0 and 1000
               Hint - you are going to need at least three variables (e.g., fib, current_num, previous_num)
               Hint 2 - instead of 3 variables, can you use a list and access the last 2 elements?

   Part 2.B (even tougher)
       2.B.1   Your challenge is to write code that will ask the user for a whole number then check if that number
               is a Fibonacci number.

               Requirements (and some helpful directions) for what your program should do:

                   1.  You must use a loop (your choosing) to cycle through the Fibonacci sequence.
                   2.  You must print out every number in the Fibonacci sequence up to the number provided.
                       2.A.    If the number is part of the sequence then provide a message indicating so.
                       2.B.    If the number is not part of the sequence then provide a message indicating so.
                   3.  Your loop should not continue past the number the user provided.
                       e.g., if the user provides 34 then your loop should not process any number higher than 34.

   No functions (found or created) aside from len() may be used. If there is a basic function you want to use
   that does not handle finding of the Fibonacci numbers - ask.
   fib=
   previous_num=
  current_num=



"""
old_num = int(input('what is your number? Must be less than 1000'))
new_num = old_num
final_product = 1
while new_num >= 1:
    final_product *= new_num
    new_num = new_num - 1
print(old_num,'!=',final_product)
fib = 0
previous_num = 0
current_num = 0