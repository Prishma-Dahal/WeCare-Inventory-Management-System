# This is main.py

# Importing required functions from read and operation modules
from read import read_inventory
from operation import view_products_with_price_sell, view_products_with_price_restock, view_products_without_price, sell_products, restock_products


# Initialize empty inventory list to store product dictionaries
inventory_list = []
# Initialize an empty list to store customer invoice details
invoice = []
# Initialize total price of sold items to 0
total_price = 0 

# Print the header banner of the system
print("\nX", "-" * 55, "x", "-" * 68, "X")


# Print store name and details
print("\t\t\t\t\t\t    WeCare Nepal          ")
print("\t\t\t\t Kamalpokhari, Kathmandu | Phone No. : 9811219122")
print("\n\t\t\t-------- ONE OF THE LEADING BEAUTY & SKINCARE BRANDS OF NEPAL --------")
print("\t\t\t\t-------- BEAUTY YOU CAN TRUST --------")
print("X", "-" * 55, "x", "-" * 68, "X")
print("__________________________________________________________________________________________________________________________________")

# Call function to read and populate inventory from file
read_inventory(inventory_list)

# Infinite loop for menu-driven interface
while True:
    # Print main menu options
    print("\n\t\t\t\t--------- WeCare Inventory Management System ---------")
    print("\t\t\t           Choose the option according to service you want")
    print("__________________________________________________________________________________________________________________________________")
    print("\nEnter 1 to View Products")
    print("Enter 2 to Sell Products")
    print("Enter 3 to Restock Products")
    print("Enter 4 to Exit")
    print("__________________________________________________________________________________________________________________________________")

    # Ask for user input
    user_input = input("\n>>>>Enter your choice (1-4): ")
    print("__________________________________________________________________________________________________________________________________")

    # Handle user input based on option selected
    if user_input == '1':
        # View inventory without price (for general viewing)
        view_products_without_price(inventory_list)
    elif user_input == '2':
        # Sell products and generate customer invoice
        sell_products(inventory_list, total_price, invoice)
    elif user_input == '3':
        # Restock inventory with new quantities
        restock_products(inventory_list)
    elif user_input == '4':
        # Exit message
        print("\n" + "*" * 130)
        print("\nThank you for shopping with us....\nPlease visit us again <3")
        print("\n" + "*" * 130)
        break  # Exit loop and terminate program
    else:
        # Handle invalid input
        print("\n" + "*" * 130)
        print("\nYour choice does not seem to match as per our requirement! Try again!")
        print("\n" + "*" * 130)
