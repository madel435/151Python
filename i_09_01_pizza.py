'''
  An event planner wants your team to a write a program that can calculate how many pizzas they
  should buy for any given event. When asked, they can respond with the number of meat eaters and
  vegetarians who will attend. Historically, meat eaters consume 2 slices of meat based pizzas and
  1 slice of the vegetarian pizzas. The vegetarians will only eat 2 slices of the vegetarian pizzas.
  Each pizza has 8 slices. When the program is ran, it should finish by informing the planner how many pizzas
  (veggie and meat) they should buy and how many slices they can expect to be left over for each type
  (e.g., only 2 people are attending and both are vegetarians. The planner should buy 1 veggie pizza and
  expect to have 4 slices left over).


  Assignment Requirements,
      (1) Actual numbers are not allowed in any calculation or print statement. You must use variable names
      (2) Have a print statement that includes pertinent info -  see above
      (3) No calculations are allowed in the print statement
      (4) When complete, run your program with the planner stating that they have
          23 meat eaters and 25 vegetarians
      (5) Take a screen shot of your running code (just the stuff in the console below).
      (6) Submit screen shot and this .py file.

  Answer the following questions (note, this should take less than 10 minutes). Don't worry about writing the code.

  1. What is the purpose of the program
TO determine how many pizza are needed to be bought and how many slices to expect to be left over.


  3. What are the known variables that need to be set by the programmer?
How much pieces of each a meat eater consumes how many a vegetarian consumes
how many pieces per pizza 8

  2. What input() is needed from the user (e.g., variables that come from the user)?

how many meat eaters
how man veggie eaters


  4. What are the formulas your program will need in order to perform the calculations that are made based on the
    input variables? For one of your calculations (i.e., amount of pizzas based on amount of slices) you are going to
    have to obtain the next highest integer anytime you have a decimal number that is not a zero (e.g., the next
    highest inter of 4.2 is 5). This concept is known as ceiling. So, if you have something like 1.3 pizzas, you
    can't order 1.3 pizzas. So, you should take 1.3 and get the next highest int value which is 2.
    Note - some code is ok/expected here: varC = varA * varB : a comment to repeat formula for diff variables is ok)

//
varC = varA * varB


  5. What output is your program going to perform?



print(
print('There will be', veggie_eater, 'vegetarians and', meat_eater, 'meat eaters.', /n 'The planner should buy', 1, 'veggie pizza and expect to have', 4,'slices left over.Also buy', 'meat pizza and expect have', 'slices leftover.'
import math

  Using #2 as a starting point, work through each of your steps as you write your code.
'''

meat_eater = int(input('how many meat eaters?'))
veggie_eater = int(input('how many vegetarians?'))
full_pizza = 8
veggie_eater_eat = 3
meat_eater_m_ate = 2
meat_eater_v_ate = 1
veggie_slices_v = veggie_eater_eat * veggie_eater
meat_slices = meat_eater_m_ate * meat_eater
meat_pizza = //
print(veggie_slices_v)
veggie_pizza = veggie_slices_v * 8
math.ceil(())

print(veggie_pizza)

#   leave import math at the top of your code. It will allow you to access math.ceil(varName) which returns the smallest
#       integral value that is greater than or equal to the specified decimal number (using ceiling: 2.1 turns into 3).
#   Ceiling is very useful when you need a whole number for something – i.e., you need 1.91 six packs of soda.
#   Can't buy 1.91 six packs – must buy 2 six packs.

# pizza = 6.5
# print(math.ceil(pizza)) just like int(input('age?')), math.ceil(varName) wrap whatever you want to change in parens
# >> 7


#   Use the area below for your code



