from datetime import datetime
from write import write_customer_bill, write_supplier_invoice, update_inventory_file

def view_products_with_price_sell(inventory_list):
    """
    Parameters:
        inventory_list (list): List of dictionaries, each containing product information.
    
    Returns:
        Displays product details for sales.
    
    Summary:
        Iterates through the inventory list and prints product details including product ID,
        name, brand, doubled selling price, quantity in stock, and country of origin in a formatted table.
        
    """
    # Display header for product table
    print("\n                                       Available Products in the Inventory")
    print("\n"+"=" * 130)
    print("Product ID\t    Name\t\t  Brand\t\t\tPrice\t\t      Quantity\t\t       Country")
    print("=" * 130)
    # Loop through inventory items and display details with doubled price
    for item in inventory_list:
        print(str(item['product_id']) + "\t\t" + item['product_name'] + "\t\t" + item['brand_name'] + "\t\t" +
              str(item['selling_price']*2) + "\t\t\t" + str(item['stock_quantity']) + "\t\t     " + item['country_origin'])
    print("\n"+"=" * 130)
    print("")

def view_products_with_price_restock(inventory_list):
    """
    Parameters:
        inventory_list (list): List of product dictionaries with keys like product_name, selling_price, etc.
    
    Returns:
        Displays product details for restock.

    Summary:
        Iterates through the inventory and displays each product's details including product ID, name, brand,
        base selling price, quantity, and country of origin in a formatted table for restocking view.
    
    """
    # Display header for restock view
    print("\n                                       Available Products in the Inventory")
    print("\n"+"=" * 130)
    print("Product ID\t    Name\t\t  Brand\t\t\tPrice\t\t      Quantity\t\t       Country")
    print("=" * 130)
    # Loop through inventory items and display details with original price
    for item in inventory_list:
        print(str(item['product_id']) + "\t\t" + item['product_name'] + "\t\t" + item['brand_name'] + "\t\t" +
              str(item['selling_price']) + "\t\t\t" + str(item['stock_quantity']) + "\t\t     " + item['country_origin'])
    print("\n"+"=" * 130)
    print("")

def view_products_without_price(inventory_list):
    """
    Parameters:
        inventory_list (list): List of dictionaries where each dictionary holds product data.
    
    Returns:
        Displays product details without price.
    
    Summary:
        Prints product ID, name, brand, quantity, and country of origin for all items in inventory,
        excluding the price, useful for general viewing.
        
    """
    # Display header for price-less view
    print("\n                                       Available Products in the Inventory")
    print("\n"+"=" * 130)
    print("Product ID\t    Name\t\t  Brand\t\t      Quantity\t\t       Country")
    print("=" * 130)
    # Loop through inventory items excluding price
    for item in inventory_list:
        print(str(item['product_id']) + "\t\t" + item['product_name'] + "\t\t" + item['brand_name'] + "\t\t" + str(item['stock_quantity']) + "\t\t     " + item['country_origin'])
    print("\n"+"=" * 130)
    print("")

def sell_products(inventory_list, total_price, invoice):
    """
    Parameters:
        inventory_list (list): List of dictionaries containing product details.
        total_price (float): The running total price of the sale.
        invoice (str): The invoice information or file to be generated for the customer.
    
    Returns:
        Sale of products and displays customer bill.
    
    Exceptions:
        ValueError: Raised when the user inputs a non-integer value for quantity or customer number.
        KeyError: Raised if the product ID entered does not exist in the inventory list.
        
    Summary:
        Allows the user to sell products, including selecting items from inventory, entering quantities,
        and applying any discounts (such as "Buy 3, get 1 free" offers). Updates inventory and generates a 
        customer bill.
        
    """
    # Display products for sale
    view_products_with_price_sell(inventory_list)
    total_free = 0
    bill_items = []

    while True:
        print("\n" + "*" * 130)
        # Get product ID or exit command
        prod_id = input("\n>>>> Enter the product ID or type 'exit': ")
        if prod_id.lower() == 'exit':
            if len(bill_items) == 0:
                print("\n" + "*" * 130)
                print("\nExiting Sales Process! No products were sold!")
                print("\n" + "*" * 130)
                return
            else:
                break

        valid = False
        # Search for product in inventory
        for item in inventory_list:
            if prod_id == str(item['product_id']):
                while True:
                    try:
                        # Get quantity input
                        quantity = int(input("\n>>>> Enter the desired quantity: "))
                        if quantity <= 0:
                            print("\n" + "*" * 130)
                            print("\nInvalid Input! Quantity must be positive!")
                            print("\n" + "*" * 130)
                            continue

                        # Calculate free items (buy 3 get 1 free)
                        free = quantity // 3
                        total_units = quantity + free

                        # Check stock availability
                        if total_units <= item['stock_quantity']:
                            item['stock_quantity'] -= total_units
                            cost = quantity * item['selling_price'] * 2
                            total_price += cost
                            total_free += free
                            # Add to bill items
                            bill_items.append({
                                'product_id': item['product_id'],
                                'product_name': item['product_name'],
                                'brand_name': item['brand_name'],
                                'quantity': quantity,
                                'free': free,
                                'unit_price': item['selling_price']
                            })
                            print("\n" + "-" * 130)
                            print("\nWe are having buy 3 get 1 free offer. So, you have received " + str(free) + " items for free.")
                            print("\n" + str(quantity) + " units of " + item['product_name'] + " added with " + str(free) + " free items.")
                            break
                        else:
                            print("\n" + "*" * 130)
                            print("\nInadequate Stock! Only " + str(item['stock_quantity']) + " available including free items. Please check the inventory again!")
                            print("\n" + "*" * 130)
                    except ValueError:
                        print("\n" + "*" * 130)
                        print("\nInvalid Input! Please enter a numeric value!")
                        print("\n" + "*" * 130)

                valid = True
                break

        if valid == False:
            print("\n" + "*" * 130)
            print("\nInvalid id!!")
            continue

        # Check if user wants to buy more
        more = input("\n>>>> Do you want to buy more? [yes or no]: ")
        if more.lower() == 'n' or more.lower() == 'no':
            break

    # Shipping option
    print("\n" + "-" * 130)
    print("\nWe have shipping offers with extra charge of Rs.500!")
    shipping_input = input("\n>>>>Do you want your products to be shipped? [yes or no]: ")
    if shipping_input.lower() == 'y' or shipping_input.lower() == 'yes':
        shipping_cost = 500
        total_price += shipping_cost
        print("\nYour shipping order is confirmed! ")
    if shipping_input.lower() == 'n' or shipping_input.lower() == 'no':
        print(" ")

    # Get customer details
    print("\n" + "-" * 130)
    customer_name = input("\n>>>> Enter customer's name: ")

    while True:
        customer_number_input = input("\n>>>> Enter customer's contact number: ")
        try:
            customer_number = int(customer_number_input)
            break
        except ValueError:
            print("\n" + "*" * 130)
            print("\nInvalid input! Only numbers are accepted for the phone number, Please try again!")
            print("\n" + "*" * 130)

    # Generate bill display
    print("\n" + "*" * 130)
    print("\n" + "=" * 130)
    print(" ")
    print("\t\t\t             ----Welcome to WeCare Cosmetics Nepal-----                  ")
    print("\n\t\t\t-------- ONE OF THE LEADING BEAUTY & SKINCARE BRANDS OF NEPAL --------")
    print("\t\t\t\t\t-------- BEAUTY YOU CAN TRUST --------")
    print("\n" + "=" * 130)
    print("\t\t\t\t                    Shop Details:                                          ")
    print("__________________________________________________________________________________________________________________________________")
    print("\n" + "Name: WeCare Cosmetics Nepal")
    print("Location: Kamal Marga, Kamal Pokhari, Kathmandu, Nepal")
    print("Services: Cosmetics, Beauty and SkinCare")
    print("Contact: 9762883484")
    print("Email: wecarenepal1@gmail.com")
    print("Website: www.WeCareNepal.com")
    print("__________________________________________________________________________________________________________________________________")
    print("\n" + "-" * 130)
    print("\t\t\t\t\t            CUSTOMER BILL")
    print("-" * 130)
    print("\n<CUSTOMER DETAILS>")
    print("Customer's Name:", customer_name)
    print("Contact no.:", customer_number)
    print("Date and Time of purchase:", datetime.now())
    print("\n<PURCHASED ITEMS DETAILS>")

    # Print each purchased item
    print("=" * 130)
    print("Product ID\t    Name\t\t  Brand\t\t\tPrice\t\t      Quantity\t\t       \tFree Items")
    print("=" * 130)
        # Loop through inventory items and display details with doubled price
    for line in bill_items:
        print(str(line['product_id']) + "\t\t" + line['product_name'] + "\t\t" + line['brand_name'] + "\t\t" +
              str(line['unit_price']*2) + "\t\t\t " + str(line['quantity']) + "\t\t\t    " + str(line['free']))
    print("\n"+"=" * 130)
    print("You have got", total_free, "free products!!")
    print("-" * 130)
    print("\nTotal: Rs" + str(total_price))
    print("\n" + "=" * 130)
    print("\n" + "*" * 130)

    # Write bill and update inventory
    write_customer_bill(customer_name, bill_items, total_price, total_free)
    update_inventory_file(inventory_list)

def restock_products(inventory_list):
    """
    Parameters:
        inventory_list (list): List of product dictionaries with current stock details.
    
    Returns:
        Restock of products and displays supplier invoice.
    
    Exceptions:
        ValueError: Raised when the user inputs a non-integer value for quantity.
        KeyError: Raised if the product ID entered does not exist in the inventory list.

    Summary:
        Allows the user to restock products by selecting items from inventory and specifying quantities.
        Handles inputs and validates if the quantity entered is within the allowed restock limit. 
        It also calculates VAT and generates a supplier invoice.
        
    """
    # Display products for restocking
    view_products_with_price_restock(inventory_list)
    print("\n" + "*" * 130)
    supplier_name = input("\n>>>> Enter the name of the supplier: ")
    restock_items = []
    restock_total = 0
    grand_total = 0
    now = datetime.now()

    while True:
        # Get product ID or exit command
        prod_id = input("\n>>>> Enter the product id that needs to be restocked or type 'exit': ")
        if prod_id.lower() == 'exit':
            if len(restock_items) == 0:
                print("\n" + "*" * 130)
                print("\nExiting Restock Process! No products were restocked!")
                print("\n" + "*" * 130)
                return
            else:
                break

        valid_id = False
        max = 5000  # Restock limit

        # Search for product in inventory
        for item in inventory_list:
            if prod_id == str(item['product_id']):
                valid_id = True

                while True:
                    try:
                        # Get restock quantity
                        quantity = int(input("\n>>>> Enter the desired quantity of products that need to be restocked: "))
                        if quantity <= 0:
                            print("\n" + "*" * 130)
                            print("\nInvalid Input! Quantity must be positive!")
                            print("\n" + "*" * 130)
                            continue
                        if quantity > max:
                            print("\n" + "*" * 130)
                            print("\nInvalid Input! Restock quantity exceeds the limit of " + str(max) + "!")
                            print("\n" + "*" * 130)
                            continue

                        # Update inventory and calculate costs
                        item['stock_quantity'] += quantity
                        cost = quantity * item['selling_price']
                        restock_total += cost
                        VAT = restock_total * 0.13
                        restock_items.append({
                            'product_id': item['product_id'],
                            'product_name': item['product_name'],
                            'brand_name': item['brand_name'],
                            'quantity': quantity,
                            'unit_price': item['selling_price'],
                            'VAT_Charge': VAT,
                        })
                        print("\n" + "-" * 130)
                        print("\n" + str(quantity) + " units were restocked.")
                        break

                    except ValueError:
                        print("\n" + "*" * 130)
                        print("\nInvalid Input! Please enter a numeric value!")
                        print("\n" + "*" * 130)

                break

        if valid_id == False:
            print("\n" + "*" * 130)
            print("\nInvalid Id!!")
            print("\n" + "*" * 130)
            continue

        # Check if user wants to restock more
        print("\n" + "-" * 130)
        more = input("\n>>>> Do you want to add more? [yes or no]")
        if more.lower() == 'n' or more.lower() == 'no':
            break

    # Calculate VAT and total
    print("\n" + "*" * 130)
    grand_total = restock_total + VAT

    # Generate invoice display
    print("\n" + "=" * 130)
    print(" ")
    print("\t\t\t             ----Welcome to WeCare Cosmetics Nepal-----                  ")
    print("\n\t\t\t-------- ONE OF THE LEADING BEAUTY & SKINCARE BRANDS OF NEPAL --------")
    print("\t\t\t\t\t-------- BEAUTY YOU CAN TRUST --------")
    print("\n" + "=" * 130)
    print("\t\t\t\t                    Shop Details:                                          ")
    print("__________________________________________________________________________________________________________________________________")
    print("\n" + "Name: WeCare Cosmetics Nepal")
    print("Location: Kamal Marga, Kamal Pokhari, Kathmandu, Nepal")
    print("Services: Cosmetics, Beauty and SkinCare")
    print("Contact: 9762883484")
    print("Email: wecarenepal1@gmail.com")
    print("Website: www.WeCareNepal.com")
    print("__________________________________________________________________________________________________________________________________")
    print("\n" + "-" * 130)
    print("\t\t\t\t\t            RESTOCK INVOICE")
    print("-" * 130)
    print("\n<SUPPLIER DETAILS>")
    print("Supplier's Name:", supplier_name)
    print("Date and Time of restock:", now)
    print("\n<RESTOCKED ITEMS DETAILS>")

    # Print each restocked item
    print("=" * 130)
    print("Product ID\t    Name\t\t  Brand\t\t\tPrice\t\t      Quantity\t\t       \tVAT")
    print("=" * 130)
    # Loop through inventory items and display details with original price
    for line in restock_items:
        print(str(line['product_id']) + "\t\t" + line['product_name'] + "\t\t" + line['brand_name'] + "\t\t" +
              str(line['unit_price']) + "\t\t\t " + str(line['quantity']) + "\t\t       " + str(line['VAT_Charge']))
    print("\n"+"=" * 130)
    print("VAT of 13% is implemented on restock of products!")
    print("-" * 130)
    print("\nTotal: Rs" + str(grand_total))
    print("\n" + "=" * 130)
    print("\n" + "*" * 130)

    '''
    # Print each restocked item
    for line in restock_items:
        print("Product: ", line['product_name'], "\t\tBrand: ", line['brand_name'], "\t\tQuantity: ", line['quantity'], "\t\tPrice: ", line['unit_price'])

    print("-" * 130)
    print("\nTotal: Rs" + str(grand_total))
    print("\n" + "=" * 130)
    print("\n" + "*" * 130)
    '''
    # Write invoice and update inventory
    write_supplier_invoice(supplier_name, restock_items, grand_total, now)
    update_inventory_file(inventory_list)
