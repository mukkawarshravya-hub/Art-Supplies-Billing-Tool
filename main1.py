def greet_customer():
    print("welcome to art supplies store")

greet_customer()    

price_per_stationary = float(input("enter the price per stationary you have taken in dollars: "))
stationary_sold = int(input("enter the number of stationary sold: "))

def calculate_total(price, stationary):
    total = price * stationary
    return total

total_cost = calculate_total(price_per_stationary, stationary_sold)

rounded_total = round(total_cost, 2)
print("total cost:", rounded_total)

amount_paid = float(input("enter the amount paid by the customer: "))

def calculate_change(paid, total):
    change = paid - total
    return change

change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)

def thank_you_message(stationary):
    if stationary >= 5:
        return "wow, big order! thanks so much for ur support!"
    else:
        return "thanks for purchasing for our store!"

closing_message = thank_you_message(stationary_sold) 

print("")
print("ART SUPPLY STORE RECEIPT")
print("price per stationary:", price_per_stationary)
print("stationary sold:", stationary_sold)
print("total cost:", total_cost)
print("amt paid:", amount_paid)
print("change due:", rounded_change)
print (closing_message)