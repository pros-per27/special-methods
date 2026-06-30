# Troski Uber

# Welcome user
name = input("Enter your name: ")
print("Welcome", name, "to Troski Uber!")

# Available destinations and fares
print("\nAvailable Destinations")
print("1. Kejetia - GHS 5")
print("2. KNUST - GHS 10")
print("3. Adum - GHS 8")

# User chooses destination
destination = input("\nEnter destination: ")

# Number of passengers
passengers = int(input("Enter number of passengers: "))

# Set fare based on destination
if destination.lower() == "kejetia":
    fare = 5
elif destination.lower() == "knust":
    fare = 10
elif destination.lower() == "adum":
    fare = 8
else:
    print("Destination not available.")
    fare = 0

# Calculate total fare
total_fare = fare * passengers

# Discount
category = input("Are you a Student, Child, or Regular? ")

if category.lower() == "student":
    total_fare = total_fare * 0.9   # 10% discount
elif category.lower() == "child":
    total_fare = total_fare * 0.8   # 20% discount

# Trip summary
print("\n----- TRIP SUMMARY -----")
print("Name:", name)
print("Destination:", destination)
print("Passengers:", passengers)!")
print("Category:", category)
print("Total Fare: GHS", total_fare)
print("Thank you for using Troski Uber





# My Chop Bar Menu Simulator

# Display menu
print("Welcome to My Chop Bar")
print("1. Fufu - GHS 20")
print("2. Banku - GHS 15")
print("3. Rice - GHS 10")

# Take order
food = input("Enter your food choice: ")
quantity = int(input("Enter quantity: "))

# Set prices
if food.lower() == "fufu":
    price = 20
elif food.lower() == "banku":
    price = 15
elif food.lower() == "rice":
    price = 10
else:
    print("Food not available")
    price = 0

# Calculate bill
total = price * quantity

# Display bill
print("\n----- BILL -----")
print("Food:", food)
print("Quantity:", quantity)
print("Total Bill: GHS", total)

print("Thank you for visiting My Chop Bar!")


