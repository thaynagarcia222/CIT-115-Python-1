#Name: Thaylianiz Garcia

#Assignment: Real Estate Analyzer with lists

#Reflection:

#What did i like about the assignment:
#I liked learning how lists can store multiple values without having to create separate variable for each value
#I liked seeing how Python could take the property values entered and calculate different sales info.

#What did i struggle with:
#I struggled with indentation, keeping my variable names consistent, and using the append method correctly.
#I also struggled with knowing where to place loops and functions.

#What is a list and how does it work:
#A list is a way to store multiple values under one variable.
#Lists can be modified by addinng, removing or sorting values.
#I used append method to add each property value to the list and the sort method to organize them from smallest to largest.

#How could a list be used in a previous project:
#I could have used a list in my previous Grade Analyzer assignment to store multiple grades entered by the user.


#Collect and validate a positive sales value

def getFloatInput(sPromptTG):
    while True:
        try:
            fValueTG=float(input(sPromptTG))
            if fValueTG>0 and fValueTG!=float('inf'):
                return fValueTG
            else:
                print('Input a number that is greater than 0.')
        except ValueError:
                print('Input a number that is greater than 0.')


#Find the median of the sorted lists

def getMedian(lstSalesTG):
    iCountTG=len(lstSalesTG)
    iMiddleTG=iCountTG//2
    if iCountTG%2==1:
        fMedianTG=lstSalesTG[iMiddleTG]
    else:
        fMedianTG=(lstSalesTG[iMiddleTG]+lstSalesTG[iMiddleTG-1])/2
    return fMedianTG

#Enter property values and add them to the lists

def main():
    lstSalesTG=[]
    sAnotherTG='Y'

    while sAnotherTG.upper()=='Y':
        fSalesPriceTG=getFloatInput('Enter property sales value:')
        lstSalesTG.append(fSalesPriceTG)
        sAnotherTG=input('Enter another value Y or N:')
        while sAnotherTG.upper()!='Y' and sAnotherTG.upper()!='N':
            sAnotherTG=input('Enter another value Y or N: ')
   
    #Sort and display each property value to user.

    lstSalesTG.sort()
    for iIndexTG in range(len(lstSalesTG)):
        print(f'Property{iIndexTG+1:<3}${lstSalesTG[iIndexTG]:12,.2f}')


    #Calculate the sales information.

    fMinimumTG=min(lstSalesTG)
    fMaximumTG=max(lstSalesTG)
    fTotalTG=sum(lstSalesTG)
    fAverageTG=fTotalTG/len(lstSalesTG)
    fMedianTG=getMedian(lstSalesTG)
    fCommissionTG=fTotalTG*.03

    #Display results in currency

    print(f'Minimum:    ${fMinimumTG:12,.2f}')
    print(f'Maximum:    ${fMaximumTG:12,.2f}')
    print(f'Total:      ${fTotalTG:12,.2f}')
    print(f'Average:    ${fAverageTG:12,.2f}')
    print(f'Median:     ${fMedianTG:12,.2f}')
    print(f'Commission:  ${fCommissionTG:12,.2f}')

main()





































