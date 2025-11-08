"""

   Data for this lab is reported by the National Records of Scotland. The data consists of all names 2010 - 2018
   https://www.nrscotland.gov.uk/statistics-and-data/statistics/statistics-by-theme/vital-events/names/babies-first-names/babies-first-names-summary-records-comma-separated-value-csv-format


   The National Records of Scotland have kept records on names given to babies from 2010 - 2018. Using this main file
   and the two files included with the lab, write a program that accomplishes the following:



   Requirements:

       Indicate how many different girl names were recorded
       Indicate how many different boy names were recorded
       Ask the user for a name
           Inform the user if the name was recorded in the both lists (e.g., Alex and Drew on both lists)
               If the name was in both lists, only indicate that it was in both lists
               (do not state it was in the girl list then state it was in the boy list then state it was in both lists)
           If the name was in one or the other list
               Inform the user if the name was recorded in the girl list
               Inform the user if the name was recorded in the boy list
           Inform the user if the name was not in either list
       You must import the modules vs copy and paste the info from the modules to this file



Answer the following questions - note, this should take less than 10 minutes and the answers are worth points


Problem Statement:  What is the purpose of your program (answer below)?


Module Names:   If you have more than one module, what are the names of your modules (answer below)?


Programmer Input: What are the known variables that can be set by the
                  programmer (i.e., programmer does not have to ask the user)?
                  For each variable - what module is it set in?
                  (answer below)


User Input:  What input() variables do you need from the user in order for your
             program to perform necessary calculations and/or output?
             (answer below)
The name needs to be imported



Process: What are the formulas your program will need to perform the decisions (if and or in) /
         calculations that are made based on the input variables (answer below)?




Output:     What is your program going to output (e.g., print() to screen)
            (answer below)?




When complete submit all of your .py files and a screen shot of your running code.
All of these files should be three separate ,py files (not zipped).


Write your code below the comments
Indicate how many different girl names were recorded
       Indicate how many different boy names were recorded
       Ask the user for a name
           Inform the user if the name was recorded in the both lists (e.g., Alex and Drew on both lists)
               If the name was in both lists, only indicate that it was in both lists
               (do not state it was in the girl list then state it was in the boy list then state it was in both lists)
           If the name was in one or the other list
               Inform the user if the name was recorded in the girl list
               Inform the user if the name was recorded in the boy list
           Inform the user if the name was not in either list
       You must import the modules vs copy and paste the info from the modules to this file
       (new_name in boya_baby_names.boy_names)and(new_name in girla_baby_names.girl_names)
"""
import boya_baby_names
import girla_baby_names
num_girl_name=len(girla_baby_names.girl_names)
num_boy_name=len(boya_baby_names.boy_names)
print('There are',num_girl_name,'girl names recorded')
print('There are',num_boy_name,'boy names recorded')
new_name=input('What is the name?')
if (new_name in boya_baby_names.boy_names)and(new_name in girla_baby_names.girl_names):
    print('Name was in both list')
elif(new_name in boya_baby_names.boy_names):
    print('Name is in the boy list')
elif(new_name in girla_baby_names.girl_names):
    print('Name is in the girl list')
else:
    print('Name is not in either list')

