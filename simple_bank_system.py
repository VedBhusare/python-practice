bal = 10000
acc_status = False

print("1.Create Acc 2.Deposit 3.Withdraw 4.Check Bal 5.exit")
ch = int(input("Enter choice: "))

while ch != 5:
    if ch == 1:
        name = input("Enter name: ")
        no = int(input("Enter acc no: "))
        print("Acc created for", name)
        acc_status = True
        
    elif ch == 2:
        if acc_status:
            depo = int(input("Enter depo amt: "))
            bal += depo
            print("Depo amt:", depo)
            print("Bal:", bal)
        else:
            print("create acc first")
            
    elif ch == 3:
        if acc_status:
            withd = int(input("Enter withdrawal amount: "))
            if withd <= bal:
                bal -= withd
                print("Withd amt:", withd)
                print("Bal:", bal)
            else:
                print("Insufficient bal")
        else:
            print("create acc first")
            
    elif ch == 4:
        if acc_status:
            print("Bal:", bal)
        else:
            print("create acc first")
            
    else:
        print("Invalid i/p ...select 1 to 5.")

    print("\n1.Create Acc 2.Deposit 3.Withdraw 4.Check Bal 5.exit")
    ch = int(input("Enter choice: "))

print("exited successfully")
