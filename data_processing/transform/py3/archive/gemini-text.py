import pandas as pd
import re

# Read input text from a file
file_path = "data.txt"  # Update with the actual file path
with open(file_path, "r") as file:
    input_text = file.read()

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Define the search strings
search_strings = ["- Kavi:", "- Chandru:"]

# Initialize an empty list to store the rows
rows = []

# Define regex patterns to extract relevant information
bike_pattern = r'(scooty|Vespa|Fesino|Fasino|Black\sactiva|activa|Dio|Access|Acess|Mastero|Maroon\sJupiter)'
duration_pattern = r'(\d+)\s+days?'
location_pattern = r'(\d+\s*\w+\s+\w+)'
amount_pattern = r'(\d+)\s+d'
deposit_pattern = r'Adv:\s*(\d+)'
contact_pattern = r'(\+?\d{2,4}[\s-]?)?\d{10}'  # Improved phone number pattern

# Iterate over each search string
for index, search_string in enumerate(search_strings, start=1):
    # Split the input text based on the search string
    entries = input_text.split(search_string)[1:]

    # Iterate over each entry to extract the details
    for entry in entries:
        lines = entry.strip().split("\n")
        details = ", ".join(lines[1:])
        # print(details)
        
        # Extract bike details using regex pattern
        bike_match = re.search(bike_pattern, details, re.IGNORECASE)
        # print(bike_match)
        bike = ", ".join(bike_match.groups()) if bike_match else None
        
        # Extract customer contact number
        contact_match = re.search(contact_pattern, details)
        contact_number = contact_match.group() if contact_match else None
        
        if contact_number:
            # Extract duration
            duration_match = re.search(duration_pattern, details, re.IGNORECASE)
            duration = duration_match.group(1) if duration_match else None
            
            # Extract location
            location_match = re.search(location_pattern, details, re.IGNORECASE)
            location = location_match.group(1) if location_match else None
            
            # Extract amount
            amount_match = re.search(amount_pattern, details, re.IGNORECASE)
            amount = amount_match.group(1) if amount_match else None
            
            # Extract deposit
            deposit_match = re.search(deposit_pattern, details, re.IGNORECASE)
            deposit = deposit_match.group(1) if deposit_match else None
            
            # Extract customer name
            customer_name_match = re.search(r'Name: ([^\n]+)', details)
            customer_name = customer_name_match.group(1) if customer_name_match else None
            
            rows.append({"S.No": len(rows) + 1, "Owner": f"Kavi" if index == 1 else "Chandru", 
                         "Name": customer_name, "Contact": contact_number,
                         "Bike": bike, "Duration": duration, "Location": location, 
                         "Amount": amount, "Deposit": deposit, })
        else:
            if bike:
                rows.append({"S.No": len(rows) + 1, "Owner": f"Kavi" if index == 1 else "Chandru", 
                             "Name": None, "Contact": None,
                             "Bike": bike, "Duration": None, "Location": None, 
                             "Amount": None, "Deposit": None, })

# Create a DataFrame from the rows
df = pd.DataFrame(rows)

# Print the DataFrame
print(df)
