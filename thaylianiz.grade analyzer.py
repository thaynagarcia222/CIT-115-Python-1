#Name: Thaylianiz Garcia
#Assignment: Grade Analyzer
#Reflection: What did you like about this assignment?
#Answer:I liked learning how to use conditional statements to calculate an average and letter grade.
#What did you struggle with?
#Answer:I struggled with comparinbg the four scores to find the lowest and calculating the average only once for both choices.
#How did you figure out how to drop the lowest grade, and how many if statements did you use?
#Answer:i used comparisionns with and to determine the lowest score.
#the lowest score decision used one if , two elif statements, and one else inside the drop choice if statement.
#i subtracted the lowest score form the total and divided by 3 the total by 4 
#Share 3 things you learned from this assignment:
#1.i learned to use int for whole number scores, strings for text and a float for calculated average.
#2.i learned to use if/elif/else statements to validate input, compare scores, and determine a letter grade
#3.i learned to format the average to one decimal place.

#Ask for the person's name and four whole-number test scores.
sNameTG = input("Name of person that we are calculating the grades for: ")

iTest1TG=int(input("Test 1: "))
iTest2TG=int(input("Test 2: "))
iTest3TG=int(input("Test 3: "))
iTest4TG=int(input("Test 4: "))

sDropLowestTG=input("Do you wish to Drop the Lowest Grade Y or N? ")

#Check for negative test scores.
if iTest1TG < 0 or iTest2TG < 0 or iTest4TG < 0:
    print("Test scores must be greater than 0")
    raise SystemExit

#Check that drop choice is Y or N.
if sDropLowestTG=="Y":
    if iTest1TG<=iTest2TG and iTest1TG<=iTest3TG and iTest1TG<=iTest4TG:
        iLowestTG=iTest1TG
    elif iTest2TG<=iTest3TG and iTest2TG<=iTest4TG:
        iLowestTG=iTest2TG
    elif iTest3TG<=iTest4TG:
        iLowestTG=iTest3TG
    else:
        iLowestTG=iTest4TG

    iTestCountTG=3
else:
    iLowestTG=0
    iTestCountTG=4

#Calculate the average.
    fAverageTG=(iTest1TG+iTest2TG+iTest3TG+iTest4TG-iLowestTG)/iTestCountTG
#Determine the letter grade
if fAverageTG>=97.0:
    sLetterGradeTG="A+"
elif fAverageTG>=94.0:
    sLetterGradeTG="A"
elif fAverageTG>=90.0:
    sLetterGradeTG="A-"
elif fAverageTG>=87.0:
    sLetterGradeTG="B+"
elif fAverageTG>=84.0:
    sLetterGradeTG="B"
elif fAverageTG>=80.0:
    sLetterGradeTG="B-"
elif fAverageTG>=77.0:
    sLetterGradeTG="C+"
elif fAverageTG>=74.0:
    sLetterGradeTG="C"
elif fAverageTG>=70.0:
    sLetterGradeTG="C-"
elif fAverageTG>=67.0:
    sLetterGradeTG="D+"
elif fAverageTG>=64.0:
    sLetterGradeTG="D"
elif fAverageTG>=60.0:
    sLetterGradeTG="D-"
else:
    sLetterGradeTG="F"

#Display the results with the average to one decimal place.
print(f"{sNameTG}test average is:{fAverageTG:.1f}")
print(f"Letter Grade for the test is: {sLetterGradeTG}")
