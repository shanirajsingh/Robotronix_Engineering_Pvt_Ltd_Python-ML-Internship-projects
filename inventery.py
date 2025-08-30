from os  import system as sys
import os

user_name = input("Enter your name:")
print(f"*** {user_name} Welcome to Smart Grocery Management System ***")
items = ['poha', 'sev', 'sugar']
qtys = [20,10,30]#dynamic_data
rates = [45,170,42]#dynamic_data
total_profit = 0
purchase = {'poha':[20,45],'sev':[10,170],'sugar':[30,42]} #static_data

# Track total sales and revenue
total_sales = {'poha':[0,0,0],'sev':[0,0,0],'sugar':[0,0,0]}#{'item_name':sold_qty,revenue,profit}



print("Curent Available Stocks")
print("-".center(24,"-"))
print('Item Name | Qty | Rate |')
print("-".center(24,"-"))
for i,q,r in zip(items, qtys, rates):
    print(f'{i:<10}|{q:^5}|{r:>6}|')
print("-".center(24,"-"))


while True:
    print('Enter 1 to add Purchase Bill')
    print('Enter 2 to show Current Stock')
    print('Enter 3 to add Sell Bill') #add -quantity
    print('Enter 4 to Track Revenue and Profit')
    print('Enter 5 to Search item')
    print('Enter 6 for Exit')
    choice = input('Enter choice:')
    if choice == '1':
        # sys('clear')
        os.system('cls')

        while(True):
            print("Enter the purchase bill")
            item = input("Enter item name:").strip().lower()
            qty = int(input("Enter item quantity:"))
            new_rate =int(input("Enter item price:"))
            if item in items:
                index = items.index(item)
                rates[index] = new_rate #(qtys[index]*rates[index] + qty*new_rate) // (qtys[index]+qty)
                qtys[index] += qty
                purchase[item][0] += qty
                purchase[item][1] = new_rate
            else:
                items.append(item)
                qtys.append(qty)
                rates.append(new_rate)
                purchase[item] = [qty, new_rate] 
                total_sales[item] = [0,0,0]
            print("Item added successfully")
            x = input("Would you like to purchase another item[Y/N]:")
            if "Y" == x.upper():
                continue    
            else:
                break
        

    elif choice == '2':
        # sys('clear')
        os.system('cls')
        print('This is your current stock')
        print("-".center(24,"-"))
        print('Item Name | Qty | Rate |')
        print("-".center(24,"-"))
        for i,q,r in zip(items, qtys, rates):
            print(f'{i:<10}|{q:^5}|{r:>6}|')
            print("-".center(24,"-"))
        

    elif choice == '3':
        # sys('clear')
        os.system('cls')
        print('Enter sell bill')
        grand_total =0
        while(True):
            item = input("Enter item name: ").strip().lower()
            if item in items:
                index = items.index(item)
                if qtys[index] > 0 and qtys[index] <= 5:
                    print(f"*******WARNING:LOW STOCK ALERT*******")
                    print(f"{qtys[index]}kg quantity is remind")  
            
                if qtys[index] == 0:
                    print(f"{item} is out of stock")
                else:
                    qty = int(input("Enter item quantity: "))
                    if qtys[index] < qty:
                        print(f"{item}'s only {qtys[index]}kg quantity is remind ")
                    else:
                        new_rate1 = int(input(f"{item}'s base price is {purchase[item][1]}rs Enter today rate:"))
                        qtys[index] -= qty
                        rates[index] = new_rate1
                        total_sales[item][0] += qty
                        total_price = qty * new_rate1
                        grand_total += total_price
                        total_sales[item][1] += total_price
                        print('Item Name | Qty | Rate |')
                        print("-".center(24, "-"))
                        print(f'{item:<10}|{qty:^5}|{new_rate1:>6}|')
                        print("-".center(24, "-"))
                        print(f'Total amount |{total_price:>7}rs|')
                        print("-".center(24, "-"))
                        print(f'Grand Total  |{grand_total:>7}rs|')
                        print("-".center(24, "-"))
                        x = input("Would you like to sell another item[Y/N]:")
                        if "Y" == x.upper():
                            continue
                        else:
                            break
            else:
                print("Item not found in stock")

    elif choice == '4':
        # sys('clear')
        os.system('cls')
        print('Track Revenue and Profit')
        print("-".center(67,"-"))
        print('Item Name | Purchase Qty | T.Sold Qty | Stock | Revenue | Profit |')
        print("-".center(67,"-"))
        for i,q,r in zip(items, qtys, rates):
            item_name = i
            purchase_qty = purchase[i][0]
            T_sold_qty = total_sales[i][0]
            stock = q
            revenue = total_sales[i][1]
            profit = total_sales[i][1]-((purchase[i][0]-q)*purchase[i][1])
            total_sales[i][2] = profit
            print(f'{item_name:<10}|{purchase_qty:^14}|{T_sold_qty:^12}|{stock:^7}|{revenue:^9}|{profit:^8}|')
        print("-".center(67,"-"))
        for i in (total_sales.values()):
            total_profit += (i[2])
        print(f'Total Profit: {total_profit} rs')
        total_profit = 0
        print("-".center(67, "-"))

    elif choice == '5':
        # sys('clear')
        os.system('cls')
        print('Search Item')
        item = input("Enter item name:").strip().lower()  
        print("-".center(67,"-"))
        print('Item Name | Purchase Qty | T.Sold Qty | Stock | Revenue | Profit |')
        print("-".center(67,"-"))
        if item in items:
            index = items.index(item)
            item_name = item
            purchase_qty = purchase[item][0]
            T_sold_qty = total_sales[item][0]
            stock = qtys[index]
            revenue = total_sales[item][1]
            profit = total_sales[item][1]-((purchase[item][0]-qtys[index])*purchase[item][1])
            total_sales[item][2] = profit
            print(f'{item_name:<10}|{purchase_qty:^14}|{T_sold_qty:^12}|{stock:^7}|{revenue:^9}|{profit:^8}|')
        print("-".center(67,"-"))
        for i in (total_sales.values()):
            total_profit += (i[2])
        print(f'Total Profit: {total_profit} rs')
        total_profit = 0
        print("-".center(67, "-"))




    elif choice == '6':
        print('Exiting the program...')
        break

    else:
        print('Choose the correct option from the menu')