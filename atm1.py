def main_menu():
    print("==============================")
    print("           ATM                 ")
    print("==============================")
    print("1. Check balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")



balance = 1000
while True:
    main_menu()
    choice = input("Choose an option: ")
    
    if choice == "1":
        print(balance)
        
    elif choice == "2":
        amount = float(input("Enter amount to deposit:"))
        if amount <= 0:
            print("Invalid amount.Deposit must be positive.")
        else:
            print("Deposit successful")    
            balance = amount + balance 
        
    elif choice == "3":
        amount = float(input("Enter amount to withdraw:"))
        if amount <=0:
            print("Invalid amount ")
        
        elif amount >= balance:
            print("Your have successfully withdrawn:" ,amount)
            balance = balance - amount 
        else:
            print("Insufficient Funds!")    
          
    
    elif choice == "4":
        exit()
           
