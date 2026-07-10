#This is write.py
from datetime import datetime  # Importing datetime module to get current date and time

def write_customer_bill(customer_name, bill_items, total_price, total_free):

    """
    parameters:
        customer_name (str): The name of the customer.
        bill_items (list): A list of dictionaries, each containing product details such as name, brand, quantity, free items, and unit price.
        total_price (float): The total price of all purchased items.
        total_free (int): The total number of free items given to the customer.

    returns:
        Writes customer bill.

    summary:
        Generates a formatted customer bill and writes it to a text file, including product details, total cost, and total free items.
        It includes the customer's name, current date, a list of purchased products with details (name, brand, quantity, free items, and price),
        and displays total cost and free items.

    """
    
    # Construct filename using customer name and current date
    filename = "Customer_Bill_" + customer_name.replace(" ", "") + "_" + str(datetime.now().year) + "_" + str(datetime.now().month) + "_" + str(datetime.now().day) + ".txt"
    file = open(filename, "w")  # Open the file in write mode
    file.write("\n" + "*" * 130 + "\n")
    file.write(" ")
    file.write("\t\t\t             ----Welcome to WeCare Cosmetics Nepal-----                  " + "\n")
    file.write("\n\t\t\t-------- ONE OF THE LEADING BEAUTY & SKINCARE BRANDS OF NEPAL --------" + "\n")
    file.write("\t\t\t\t\t-------- BEAUTY YOU CAN TRUST --------" + "\n")
    file.write("\n" + "_" * 130 + "\n")
    file.write("\n\t\t\t\t                    Shop Details:                                          " + "\n")
    file.write("__________________________________________________________________________________________________________________________________" + "\n")
    file.write("\n" + "Name: WeCare Cosmetics Nepal" + "\n")
    file.write("Location: Kamal Marga, Kamal Pokhari, Kathmandu, Nepal" + "\n")
    file.write("Services: Cosmetics, Beauty and SkinCare" + "\n")
    file.write("Contact: 9762883484" + "\n")
    file.write("Email: wecarenepal1@gmail.com" + "\n")
    file.write("Website: www.WeCareNepal.com" + "\n")
    file.write("__________________________________________________________________________________________________________________________________" + "\n")
    file.write("\n" + "-" * 130 + "\n")
    file.write("\t\t\t\t\t            CUSTOMER BILL" + "\n")
    file.write("-" * 130 + "\n")
    file.write("\n<CUSTOMER DETAILS>" + "\n")
    file.write("Customer's Name:" + customer_name + "\n")
    file.write("Date and Time of purchase:" + str(datetime.now()) + "\n\n")
    file.write("\n<PURCHASED ITEMS DETAILS>" + "\n")

    # Print each purchased item
    file.write("=" * 130 + "\n")
    file.write("Product ID\t    Name\t\t  Brand\t\t\tPrice\t\t      Quantity\t\t       \tFree Items" + "\n")
    file.write("=" * 130 + "\n")
        # Loop through inventory items and display details with doubled price
    for line in bill_items:
        file.write(str(line['product_id']) + "\t\t" + line['product_name'] + "\t\t" + line['brand_name'] + "\t\t" +
              str(line['unit_price']*2) + "\t\t\t " + str(line['quantity']) + "\t\t\t    " + str(line['free']) + "\n")
    file.write("\n"+"=" * 130 + "\n")
    file.write("You have got" + str(total_free) + "free products!!" + "\n")
    file.write("-" * 130 + "\n")
    file.write("\nTotal: Rs" + str(total_price) + "\n")
    file.write("\n" + "*" * 130 + "\n")
    file.close()  # Close the file
    
    
def write_supplier_invoice(supplier_name, restock_items, grand_total, now):

    """
    parameters:
        supplier_name (str): The name of the supplier.
        restock_items (list): A list of dictionaries with keys like 'product_name', 'brand_name', 'quantity', and 'unit_price'.
        grand_total (float): The total price for all restocked items.
        now (datetime): A datetime object representing the current date and time.

    return:
        Writes supplier invoice.

    summary:
        Generates a formatted supplier invoice and writes it to a text file, including product details and total cost.
        It records the supplier's name, current date,details of restocked products (name, brand, quantity, and unit price),
        and the total cost of all restocked items.
        
    """
    
    # Construct filename using supplier name and current date
    filename = "Supplier_Invoice_" + supplier_name.replace(" ", "") + "_" + str(now.year) + "_" + str(now.month) + "_" + str(now.day) + ".txt"
    file = open(filename, "w")  # Open file in write mode
    file.write("\n" + "*" * 130 + "\n")
    file.write(" ")
    file.write("\t\t\t             ----Welcome to WeCare Cosmetics Nepal-----                  " + "\n")
    file.write("\n\t\t\t-------- ONE OF THE LEADING BEAUTY & SKINCARE BRANDS OF NEPAL --------" + "\n")
    file.write("\t\t\t\t\t-------- BEAUTY YOU CAN TRUST --------" + "\n")
    file.write("\n" + "_" * 130 + "\n")
    file.write("\n\t\t\t\t                    Shop Details:                                          " + "\n")
    file.write("__________________________________________________________________________________________________________________________________" + "\n")
    file.write("\n" + "Name: WeCare Cosmetics Nepal" + "\n")
    file.write("Location: Kamal Marga, Kamal Pokhari, Kathmandu, Nepal" + "\n")
    file.write("Services: Cosmetics, Beauty and SkinCare" + "\n")
    file.write("Contact: 9762883484" + "\n")
    file.write("Email: wecarenepal1@gmail.com" + "\n")
    file.write("Website: www.WeCareNepal.com" + "\n")
    file.write("__________________________________________________________________________________________________________________________________" + "\n")
    file.write("\n" + "-" * 130 + "\n")
    file.write("\t\t\t\t\t            RESTOCK INVOICE" + "\n")
    file.write("-" * 130 + "\n")
    file.write("\n<SUPPLIER DETAILS>" + "\n")
    file.write("Supplier's Name:" + supplier_name + "\n")
    file.write("Date and Time of restock:" + str(datetime.now()) + "\n\n")
    file.write("\n<RESTOCKED ITEMS DETAILS>" + "\n")

    # Print each restocked item
    file.write("=" * 130 + "\n")
    file.write("Product ID\t    Name\t\t  Brand\t\t\tPrice\t\t      Quantity\t\t       \tVAT" + "\n")
    file.write("=" * 130 + "\n")
    # Loop through inventory items and display details with original price
    for line in restock_items:
        file.write(str(line['product_id']) + "\t\t" + line['product_name'] + "\t\t" + line['brand_name'] + "\t\t" +
              str(line['unit_price']) + "\t\t\t " + str(line['quantity']) + "\t\t       " + str(line['VAT_Charge']) + "\n")
    file.write("\n"+"=" * 130 + "\n")
    file.write("VAT of 13% is implemented on restock of products!" + "\n")
    file.write("-" * 130 + "\n")
    file.write("\nTotal: Rs" + str(grand_total) + "\n")
    file.write("\n" + "*" * 130 + "\n")
    file.close()  # Close the file
    '''
    file.write("\n")  
    file.write("\n"+"*" * 120)  
    file.write("\n\t\t\t\t\t\tWeCare Nepal")  
    file.write("\n\t\t\t\t Kamalpokhari, Kathmandu | Phone No. : 9811219122")  
    file.write("\n"+"-" * 120)  
    file.write("\n\t\t\t\t\t\tSUPPLIER INVOICE")  
    file.write("\n"+"-" * 120)  
    file.write("\n")  
    file.write("\n"+"Supplier: " + supplier_name + "\n")  
    file.write("Date: " + str(now) + "\n\n")  # Write current date and time

    # Iterate through the restocked items and write their details
    for line in restock_items:
        file.write("Product: " + line['product_name'] + "\tBrand: " + line['brand_name'] + "\tQuantity: " + str(line['quantity']) + "\tPrice: " + str(line['unit_price']) + "\n")

    file.write("\nTotal: Rs" + str(grand_total) + "\n")  # Write total restock cost
    file.write("\n")  
    file.write("*" * 120)  
    file.close()  # Close the file
    '''
def update_inventory_file(inventory_list):

    """
    parameters:
        inventory_list (list): A list of dictionaries where each dictionary represents a product and its details.

    return:
        Upadtes inventory file.

    summary:
        This function updates the 'inventory.txt' file by overwriting it with the current inventory data.
        It loops through each item in the inventory list and writes product details like ID, name, brand,selling price,
        quantity, and origin into the file as comma-separated values.
    """
    
    file = open("inventory.txt", "w")  # Open inventory file in write mode

    # Loop through each item in the inventory list
    for item in inventory_list:
        # Format each product's data into CSV format
        line = str(item['product_id']) + "," + item['product_name'] + "," + item['brand_name'] + "," + str(item['selling_price']) + "," + str(item['stock_quantity']) + "," + item['country_origin']
        file.write(line + "\n")  # Write the formatted string to file

    file.close()  # Close the inventory file
