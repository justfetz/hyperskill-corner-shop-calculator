from time import process_time_ns

#print("Prices:")
#print("Bubblegum: $2")
#print("Toffee: $0.2")
#print("Ice cream: $5")
#print("Milk chocolate: $4")
#print("Doughnut: $2.5")
#print("Pancake: $3.2")


bubble_gum_total = 202
toffee_total = 118
ice_cream_total = 2250
milk_chocolate_total = 1680
doughnut_total = 1075
pancake_total = 80

earned_amount = bubble_gum_total + toffee_total + ice_cream_total + milk_chocolate_total + doughnut_total + pancake_total
print("Earned amount:")
print("Bubblegum:", f"${bubble_gum_total:.2f}")
#print("$",bubble_gum_total)
print("Toffee:", f"${toffee_total:.2f}")
#print("$", toffee_total)
print("Ice cream:", f"${ice_cream_total:.2f}")
#print("$", ice_cream_total)
print("Milk chocolate:", f"${milk_chocolate_total:.2f}")
#print("$", milk_chocolate_total)
print("Doughnut:", f"${doughnut_total:.2f}")
#print("$", doughnut_total)
print("Pancake:" , f"${pancake_total:.2f}")
#print("$", pancake_total)
#print(" ")
print("Income:", f"${earned_amount:.2f}")

staff_expenses = input("Staff expenses:")
staff_expenses = int(staff_expenses)

other_expenses = input("Other expenses:")
other_expenses = int(other_expenses)
costs = staff_expenses + other_expenses

print("Net Income:", f"${earned_amount-costs:.2f}")