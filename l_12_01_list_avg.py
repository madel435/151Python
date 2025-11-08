"""
For this challenge we are going to directly practice lists that averages scores that are
provided by the user. Therefore, we will not be writing pseudo code. Instead, write your
code directly below each requirement (not everything at the bottom)

When complete, run your program with the following scores being entered 
  by the user: 50, 60, 70, 80, 90.
Then, raise your hand to have your work assessed. Once finished, submit your python file
    (only your .py file not a .zip or .gz or etc.) and a screen shot of your running program
    (the console down below - no need to show code)

Hint - Use zyBook 3.2 as a reference for this challenge (Table 3.2.1 is great)
"""


# ask user for two scores
score1 = int(input('first score'))
score2 = int(input('second score'))

# create a new list that contains those two scores

total = [score1,score2]

# using the scores that are in your list (not the variables themselves), 
# print a sentence similar to the one below
#   I see your first score was 50.0 and your second score was 60.0
#       note - score numbers will be the numbers that the user provided
print('I see your first score was', total[0], 'and your second score was', total[1])

# append your score list with three more scores as obtained from the user (i.e., input())
score3 = int(input('third score'))
total.append(score3)
score4 = int(input('four score'))
total.append(score4)
score5 = int(input('fifth score'))
total.append(score5)

# print your list (i.e., print(all_scores)). It should look like the following:
#       [50.0, 60.0, 70.0, 80.0, 90.0]  (elements / scores will vary)

print(total)



# print the lowest score found in your list. The print should look something like:
#   I see your lowest score was a 50.0
minn = min(total)
print('I see your lowest score was',minn)




# print the highest score found in your list. The print should look something like:
#   I see your highest score was a 90.0
high = max(total)
print('I see your highest score was a',high)




# calculate and print the average of the scores. The print should look something like:
#   Your average is 70.0
#   *note - you are not allowed to use any numbers (e.g., 5) in your calculation nor
#           are you allowed to set a variable that uses a static number (e.g., num_scores = 5)
#           for the most part, don't use the number 5. Figure out another way to access
#           the amount of elements in your list
summ=sum(total)
avg = sum(total)/len(total)
print('Your average is:', avg)


# remove the lowest score and then print your list (e.g., print(all_scores))

total.remove(minn)
print(total)
summ=sum(total)
avg = sum(total)/len(total)
print('With the lowest score dropped, your new average is:', avg)



# average your list with the lowest score removed and provide the new average
#   e.g., - With the lowest score dropped, your new average is 75.0
#   *note - you are not allowed to use any numbers (e.g., 4) in your calculation nor
#           are you allowed to set a variable that uses a static number (e.g., num_scores = 4)
#           for the most part, don't use the number 4. Figure out another way to access
#           the amount of elements in your list




