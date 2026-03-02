print("Thomas Whalen")

'''
Checkout:
You are creating a simple cash register program for a food truck. Your program should allow the user to repeatedly
enter an item name and amount of that item that they're buying, until they type 'Done' for an item name. You should then
output the name of each item they bought, the amount of each item they bought, the total price of each item, the amount
of tax to add on (6.25% of subtotal), and a total cost (food total plus tax). 
'''

# Item Variables
burger = 0
cheeseburger = 0
fries = 0
tots = 0
drink = 0

burgerprice = 3
cheeseprice = 3.5
friesprice = 1.5
totsprice = 2.25
drinkprice = 1

burgeramount = 0
cheeseamount = 0
friesamount = 0
totsamount = 0
drinkamount = 0

# Item Ask Function
def itemcall():
    global burger
    global cheeseburger
    global fries
    global tots
    global drink

    global burgerprice
    global cheeseprice
    global friesprice
    global totsprice
    global drinkprice

    global burgeramount
    global cheeseamount
    global friesamount
    global totsamount
    global drinkamount

    item = input ("Enter an item: ")
    if item == "Burger":
        burgeramount = input("Enter an amount: ")
        burger += int(burgeramount)
        itemcall()
    else:
        if item == "Cheeseburger":
            cheeseamount = input("Enter an amount: ")
            cheeseburger += int(cheeseamount)
            itemcall()
        else:
            if item == "Fries":
                friesamount = input("Enter an amount: ")
                fries += int(friesamount)
                itemcall()
            else:
                if item == "Tots":
                    totsamount = input("Enter an amount: ")
                    tots += int(totsamount)
                    itemcall()
                else:
                    if item == "Drink":
                        drinkamount = input("Enter an amount: ")
                        drink += int(drinkamount)
                        itemcall()

    # Checks if a certain word or 'menu item' is typed, if so, adds the amount to a variable

itemcall()

# Final Prices
bill = (burgerprice * burger) + (cheeseprice * cheeseburger) + (friesprice * fries) + (totsprice * tots) + (drinkprice * drink)

burgerFinal = (burgerprice * burger)
cheeseFinal = (cheeseprice * cheeseburger)
friesFinal = (friesprice * fries)
totFinal = (totsprice * tots)
drinkFinal = (drinkprice * drink)

# Tax Calculations
salesTax = float(bill * 0.0625) # 6.25% decimalized is 0.0625
finalBill = bill + salesTax # Adds the sales tax to bill for final bill (bill with tax)

# Receipt Format
print("Burger" + "		" + str(burgeramount) + "		$" + str(burgerFinal))
print("Cheeseburger" + "		" + str(cheeseamount) + "		$" + str(cheeseFinal))
print("Fries" + "		" + str(friesamount) + "		$" + str(friesFinal))
print("Tots" + "		" + str(totsamount) + "		$" + str(totFinal))
print("Drink" + "		" + str(drinkamount) + "		$" + str(drinkFinal))
print ("Tax			$"+ str(salesTax))
print ("Total		$"+ str(finalBill))