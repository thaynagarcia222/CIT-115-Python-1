#Name: Thaylianiz Garcia
#Assignment: Final Project- Banking System
#Reflection:
#What did i like about this assignment:
#i liked how this assignment incorporated everything we learned throughout the semester into one program
#i enjoyed creating an interactive banking system and seeing how functions,lists,and loops could work together

#What did i struggle with:
#i struggled with keeping my variable names consistent.
#i struggled with indentation, and formatting transaction history.
#i struggled with how to organize multiple functions within one program.

#What did i learn this semester:
#i learned the fundamentals of python and how different programming concepts work together.
#i learned how to validate user input, handle errors, format strings and write info to files.
#each assignment helped for the final project, from learning about loops and interest
#calculations to understanding how to use functions and lists.
#each assignment covered a topic that helped me better understand how to make the banking system.

#Collect and validate users input

def PromptForInput(sPromptTG):
    while True:
        try:
            fAmountTG=float(input(sPromptTG))
            if fAmountTG>0:
               return fAmountTG
            else:
                print('Enter a number > 0.')
        except ValueError:
            print('Enter a number greater than 0.')
                

#Deposit users money into the account

def Deposit(fBalanceTG,lstTransactionsTG):
    fAmountTG=PromptForInput('Enter deposit amount:')
    fBalanceTG=fBalanceTG+fAmountTG
    lstTransactionsTG.append(f'Deposited: ${fAmountTG:,.2f}')
    print(f'Deposit successful! New Balance: ${fBalanceTG:,.2f}')
    return fBalanceTG

#Withdraw users money from the account

def Withdraw(fBalanceTG,lstTransactionsTG):
    fAmountTG=PromptForInput('Enter withdrawal amount: ')

    if fAmountTG>fBalanceTG:
        print('Insufficient funds.')
    else:
        fBalanceTG=fBalanceTG-fAmountTG
        lstTransactionsTG.append(f'Withdrew: ${fAmountTG:,.2f}')
        print(f'Withdrawal successful! New balance: ${fBalanceTG:,.2f}')
    return fBalanceTG

#Display users current account balance

def CheckBalance(fBalanceTG):
    print(f'Your current balance is: ${fBalanceTG:,.2f}')



#Display the transaction history of the user

def TransactionHistory(lstTransactionsTG):
    print('Transaction History:')
    if len(lstTransactionsTG)==0:
        print('No transactions avaliable.')
    else:
        print('+--------------------------------------+')
        for sTransactionsTG in lstTransactionsTG:
            print(f'|{sTransactionsTG:<38}|')
        print('+--------------------------------------+')

#Calculate and apply monthly interest

def InterestApplication(fBalanceTG,lstTransactionsTG):
    if fBalanceTG==0:
        print('Balance is 0. No interest will be calculated.')
    else:
        fRateTG=PromptForInput('Enter interest rate:')
        fInterestTG=fBalanceTG*(fRateTG/100/12)
        fBalanceTG=fBalanceTG+fInterestTG
        lstTransactionsTG.append(f'Interest: ${fInterestTG:12,.2f}')
        print(f'Interest applied: ${fInterestTG:,.2f}')
        print(f'New balance: ${fBalanceTG:12,.2f}')
    return fBalanceTG


#Create a bank statement text file

def ProduceStatement(fBalanceTG,lstTransactionsTG):
    outfileTG=open('TGBankStatements.txt','w')
    outfileTG.write('Python Mini Banking System\n')
    outfileTG.write('Transaction History:\n')
    if len(lstTransactionsTG)==0:
       outfileTG.write('No transactions available.\n')
    else:
        for sTransactionsTG in lstTransactionsTG:
            outfileTG.write(sTransactionsTG+'\n')
        outfileTG.write('\n')
        outfileTG.write(f'Number of transactions:{len(lstTransactionsTG)}\n')
        outfileTG.write(f'Ending Balance: ${fBalanceTG:12,.2f}\n')
        outfileTG.close()



#Main function and menu for user
def main():
    fBalanceTG=0.0
    lstTransactionsTG=[]
    sOptionTG=' '
    while sOptionTG!='6':
        print()
        print("Welcome to Thaylianiz's Python Mini Banking System")
        print('1. Deposit Money')
        print('2. Withdraw Money')
        print('3. Check Balance')
        print('4. View Transaction History')
        print('5. Calculate and Apply Interest')
        print('6.Exit')
        sOptionTG=input('Choose an option (1-6): ').strip()
        if sOptionTG=='1':
            fBalanceTG=Deposit(fBalanceTG,lstTransactionsTG)
        elif sOptionTG=='2':
            fBalanceTG=Withdraw(fBalanceTG,lstTransactionsTG)
        elif sOptionTG=='3':
            CheckBalance(fBalanceTG)
        elif sOptionTG=='4':
            TransactionHistory(lstTransactionsTG)
        elif sOptionTG=='5':
            fBalanceTG=InterestApplication(fBalanceTG,lstTransactionsTG)
        elif sOptionTG=='6':
            ProduceStatement(fBalanceTG, lstTransactionsTG)
            print('Thank you using the banking system.')
            print('Statement generated. Goodbye!')
        else:
            print('Invalid option. Enter a number from 1 to 6.')


main()
        




























































