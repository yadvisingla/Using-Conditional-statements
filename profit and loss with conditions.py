actual_cost = float(input("Enter the actual cost: "))
selling_price = float(input("Enter the selling price: "))

if selling_price > actual_cost:
    profit = selling_price - actual_cost
    print(f"you made a profit of {profit}")

elif selling_price == actual_cost:
    print("There is no profit or loss.")

else:
    loss = actual_cost - selling_price
    print(f"you incurred a loss of {loss}")
    