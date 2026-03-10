from ATMExcept import DepositeError,WithDrawError,InSufficientFundError

balance=500.00 #minimum balance


def deposit():
    damt=float(input("Enter your deposite amount:"))
    if(damt<=0):
        raise DepositeError
    else:
        global balance
        balance+=damt
        print("\t Your Account xxxxxxxxxx123 Credited with INR:{}".format(damt))
        print("\t NOW Your Account xxxxxxxxxx123 Balance After Deposit:{}".format(balance))

def withdraw():
    global balance
    wamt=float(input("Enter your Withdraw amount:"))
    if(wamt<=0):
        raise WithDrawError
    else:
        if(wamt+500>balance):# make minimum bal
            raise InSufficientFundError
        else:

            balance=balance-wamt
            print("\t Your Account xxxxxxxxxx123 Debited with INR:{}".format(wamt))
            print("\t NOW Your Account xxxxxxxxxx123 Balance after Withdraw:{}".format(balance))

def balance_enquiry():
    print("\t NOW Your Account xxxxxxxxxx123 Balance is:{}".format(balance))
