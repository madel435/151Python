"""
    You run a bungee jumping company that sets up jumps on bridges all around 
    the world. The goal is to allow someone to jump off the bridge and have 
    their head barely touch the water. For each bridge jump, you must correctly 
    calculate the length of the cord to ensure the jumper's head touches the
    water. Rather than doing it on paper for every jumper/bridge, you decide to 
    write a computer program. So, based on years of experience of calculating 
    the length of the cord by hand, you know your program is going
    to need to use the: 
        - height of the person, 
        - weight of the person, 
        - height of the bridge,
    to calculate the:
        - length of stretch based on the person's weight (.05 feet per pound) 
        - length of the cord needed based on
            - the distance between the jump platform and the water, the amount 
              of stretch, and the height of the person
    The program should 
        - have the programmer enter in known variables
        - ask the user for the appropriate variables
        - do the appropriate calculations
        - output the correct length of the cord.
        
    Things to note: when your program obtains numbers from the user, make sure 
    it converts them to floats similar to the example in the zyBook zyDE 1.4.1: 
    Basic input (i.e., they converted to int for dog_years = int(input('Enter 
    age of dog: ')), use float instead. For simplicity sake, assume everyone is 
    6.0 (make sure you use 6.0 with the zero) feet tall. Also, your program 
    should ask the person their name and return it to them in a statement with 
    the answer to this challenge (see below for an example statement with 
    random numbers). 
    
    What is your name? Pat
    What is your weight? 100
    What is the bridge height? 100
    Hi Pat I see you weight is 100.0 pounds and you are jumping off of a 100.0 
    foot bridge. You will need 89.0 feet of cord.
    
    Note -  do not write code in this section as it will not run. This is 
            because the triple quotes on line 1 and line 54 cause any text in 
            between to be ignored when you run the program. 



Problem Statement:  What is the purpose of your program (answer below)?
The purpose is to find out how long the bungee cord needs to be.



Programmer Input: What are the known variables that can be set by the
                  programmer (i.e., programmer does not have to ask the user)?
                  (answer below - Do not write code!)
                  Name Weight Bridge Height



User Input:  What input() variables do you need from the user in order for your
             program to calculate the cord length?
             (answer below - Do not write code!)
Height


Process: What are the formulas your program will need to perform the
         calculations that are made based on the input variables (answer below no code)?
How much it stretches and the distance the bungee needs to cover

(0.05*100)
(100-4)
(96-2)
(94)
Output:     What is your program going to output (e.g., print ___ to screen)
            (answer below)?
print(bungeelength)



Test:   On a piece of paper, see if your formulas provide you with a
        reasonable answer.

"""

# this is a single line comment that will be ignored when you run the program

# Write your code below this text. This will be your actual program.


height = (6)
stretch = 0.5
bridge_height = int(input('what is the bridge height: '))
weight = int(input('weight?'))
total_stretch = (stretch*weight)
length = (bridge_height-height-total_stretch)
print('Chord_Length:',length)


