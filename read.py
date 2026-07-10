#This is read.py
def read_inventory(inventory_list):

    """
    parameter:
        inventory_list (list): A list of dictionaries where each dictionary represents a product and its details.

    return:
        Reads inventory file.

    Exception:
        FileNotFoundError: Raised if the "inventory.txt" file does not exist, displaying an 
        error message and continuing without crashing.

    summary:
        Opens the 'inventory.txt' file and reads its contents line by line. 
        Each line is split by commas to extract product details such as product ID, name, brand, selling price, stock quantity, and country of origin. 
        These details are used to create a dictionary for each product, which is then appended to the given inventory list. 
        If the file is not found, an error message is displayed.

    """

    try:
        file = open("inventory.txt", "r")  # Open the inventory.txt file in read mode
        lines = file.readlines()  # Read all lines from the file and store them in a list
        file.close()  # Close the file after reading

        # Iterate through each line from the file
        for line in lines:
            fields = line.split(',')  # Split the line by commas into a list of fields

            # Check if the line has at least 6 fields to avoid errors
            if len(fields) >= 6:
                # Create a dictionary from the fields with proper data types
                products = {
                    'product_id': int(fields[0]),  # Convert product ID to integer
                    'product_name': fields[1],  # Product name as string
                    'brand_name': fields[2],  # Brand name as string
                    'selling_price': float(fields[3]),  # Convert price to float
                    'stock_quantity': int(fields[4]),  # Convert quantity to integer
                    'country_origin': fields[5].strip()  # Remove whitespace from country name
                }
                inventory_list.append(products)  # Add the product dictionary to the inventory list
    
    except FileNotFoundError:
        print("\n" + "*" * 130)  
        print("\nError! Inventory file not found!")  # Show error if file is missing
        print("\n" + "*" * 130) 
