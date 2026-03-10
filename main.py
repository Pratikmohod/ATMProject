from ATMMenu import menu
from ATMExcept import DepositeError,WithDrawError,InSufficientFundError
from  ATMOperations import deposit,withdraw,balance_enquiry
while(True):
    try:
        menu()
        ch=int(input("Enter your choice:"))
        match(ch):
            case 1:
                try:
                    deposit()
                except DepositeError:
                    print("DON'T ENTER ZERO OR _VE VALUES FOR DEPOSITE")
                except ValueError:
                    print("DONT ENTER ALNUM,STR AND SYMBOLS")
            case 2:
                try:
                    withdraw()
                except WithDrawError:
                    print("DON'T ENTER ZERO OR _VE VALUES FOR WITHDRAW")
                except InSufficientFundError:
                    print("YOUR ACCOUNT DOES NOT CONTAIN SUFFICIENT FUNDS")
                except ValueError:
                    print("DONT ENTER ALNUM,STR AND SYMBOLS")
            case 3:balance_enquiry()
            case 4:
                print("Thanks for yousing the project")
                break
            case _:
                print("\tYour Selected Operation is Wrong-try again")
    except ValueError:
        print("Don't Enter alums,str,symbols is wrong try again")

