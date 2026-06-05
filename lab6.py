#Calculate the total cost: price = 250, quantity = 5, discount = 10%. Apply 13% tax on the discounted price. 
price=250
quantity=5
discount=10/100
tax=13/100
total_cost=price*quantity
discounted_price=total_cost-(total_cost*discount)
final_price=discounted_price+(discounted_price*tax)
print("Total_cost:",total_cost)
print("Discounted_price:",discounted_price)
print("The taxed amount is:",final_price)

