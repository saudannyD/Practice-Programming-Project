#Saudanny De Los Santos 
#9/14/2025
#ProgProj1.py
#Calculates the real cost per shirt when Emma buys 2 shirts and gets a third free. The user enters the price, and the program shows the effective cost per shirt.


# Program to calculate the effective cost per shirt
# John buys 2 shirts and gets the third one free

# Ask the user for the price of a shirt
shirt_price = float(input("Please enter the price of a shirt: "))

# Calculate the total cost (pays for 2 shirts out of 3)
total_paid = 2 * shirt_price

# Calculate the effective price per shirt
effective_price_per_shirt = total_paid / 3

# Display the result to the user
print("The effective cost per shirt is:", effective_price_per_shirt)
