class ATM:
    def __init__(self,name,acc_no,acc_pass,ammount):
        self.name = name
        self.acc_no = acc_no
        self.acc_pass = acc_pass
        self.ammount = ammount
    
    def credit(self,credit_ammount):
        self.ammount+=credit_ammount
        print("ammount added sucessfully...")
        print("current balance :",self.ammount)

    def debit(self,debit_ammount):
        self.ammount-=debit_ammount
        print("ammount deducted sucessfully...")
        print("current balance :",self.ammount)

    def CheckBalance(self):
        print("current balance :",self.ammount)

    def AccountnoPrint(self):
        print("YOUR ACCOUNT NO. IS : ",self.acc_no)

    def ChangePass(self,password):
        self.acc_pass=password
        print("password changed sucessfully")
    
print("OPEN ACCOUNT...")

name = input("enter account holder name : ")
acc_no = int(input("enter account number : "))
password = input("enter the password you want to keep : ")
ammount = int(input("enter the opening balance of account : "))

acc1 = ATM(name,acc_no,password,ammount)

passw = input("enter your password")

i=1
while i<=3:
    if passw == acc1.acc_pass:
        print("1 for add balance")
        print("2 for deduct balance")
        print("3 check balance")
        print("4 print account number")
        print("5 change password ")
        print("6 exit")
         
        choice=int(input("enter your choice : "))
        if choice == 1:
            ammt = int(input("enter the ammount you want to add : "))
            acc1.credit(ammt)
        elif choice == 2:
            ammt = int(input("enter the ammount you want to deduct : "))
            acc1.credit(ammt)
        elif choice == 3:
            acc1.CheckBalance()
        elif choice == 4:
            acc1.AccountnoPrint()
        elif choice == 5:
            new_pass = input("enter the new password : ")
            acc1.ChangePass
        elif choice == 6:
            break
        else:
            print("invalid input so the process is terminating...")
            break

    else:
        if i == 1:
            print("wrong paswsword")
            print("you have 2 attempt more")
        if i == 2:
            print("wrong paswsword")
            print("last attempt remain")
        if i == 3:
            print("wrong paswsword")
            print("gand mara loudu")
            break

        i+=1
