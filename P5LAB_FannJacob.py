# Jacob Fann
# 11/14/2026
# P5LAB
# Using functions on an old assignment


def disperse_change(change):
    #Convert the float value into an integer
    change = int(change * 100)

        
    if change == 0:
        print("No Change Due")

    #Calculate the amount of each coin needed
    #integer division - //


    num_dollars = change // 100
    change = change - (num_dollars * 100)

    num_quarters = change // 25
    change = change - (num_quarters * 25)

    num_dimes = change // 10
    change = change - (num_dimes * 10)

    num_nickles = change // 5
    change = change - (num_nickles *5)

    num_pennies = change // 1

    #Display coins owed

    if num_dollars > 0:
        print(num_dollars,  end=" ")
        if num_dollars == 1:
            print("Dollar")
        else:
            print("Dollars")
            
    if num_quarters > 0:
        print(num_quarters,  end=" ")
        if num_quarters == 1:
            print("Quarter")
        else:
            print("Quarters")

    if num_dimes > 0:
        print(num_dimes,  end=" ")
        if num_dimes == 1:
            print("Dime")
        else:
            print("Dimes")

    if num_nickles > 0:
        print(num_nickles,  end=" ")
        if num_nickles == 1:
            print("Nickle")
        else:
            print("Nickles")

    if num_pennies > 0:
        print(num_pennies,  end=" ")
        if num_pennies == 1:
            print("Penny")
        else:
            print("Pennies")

def cash_get(owed):
     # Get float input from the user
    cash = float(input("How much cash will you put in the self-checkout? "))
    # Calculate how much change is left over
    change = cash - owed
    # Check if amount given is enough to cover amount owed
    if owed < cash:
        print("Here is your change. Thank you, please come again!")
        disperse_change(change)
    elif cash < 0:
        print("How did you manage to put negative money in? Please try again.")
        cash_get(owed)
    else:
        # Subtract amount given from owed amount, tell user their new amount they owe
        print("Not enough money! Please insert more.")
        owed = owed - cash
        print(f"You now owe: {owed:.2f}")
        # Call this funtion again to redo the process until enough is given
        cash_get(owed)

def main():
    import random

    # Generate random  number of money owed
    owed = round(random.uniform(0.01, 100.00), 2)
    print(f"You owe {owed}")
    cash_get(owed)

if __name__ == "__main__":
    main()

    
