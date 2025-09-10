import pandas as pd
import re
from tabulate import tabulate



# Read input text from a file
file_path = "data.txt"  # Update with the actual file path
with open(file_path, "r") as file:
    input_text = file.read()

pd.set_option('display.max_rows', None)
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Define the search strings
search_strings = ["- Kavi:", "- Chandru:"]

# Define a dummy character to mark the start and end of each entry
dummy_char = "|"

# Mark the start and end of each entry with the dummy character
for search_string in search_strings:
    input_text = input_text.replace(search_string, f"{dummy_char}{search_string}")

# Split the input text based on the dummy character
entries = input_text.split(dummy_char)[1:]


# print(entries)

# Initialize an empty list to store the rows
rows = []

# Define regex patterns to extract relevant information
bike_pattern = r'(scooty|Vespa|Fesino|Fasino|Black\sactiva|activa|Dio|Access|Acess|Mastero|Maroon\sJupiter)'
duration_pattern = r'(\d+)\s+days?'
# location_pattern = r'(\d+\s*\w+\s+\w+)'
location_pattern = r'\b(?:resort|hotel|inn|restaurant|hostel|kadal|garden|auro|bay|villa|hill|cove|gh|cottage|guest(?:\s+house)?|court|grand|zostel)\b'


amount_pattern = r'(\b[1-9]\d{2}\b)'
# deposit_pattern = r'(?:d|deposit)\s*(\d{4})|(\d{4})\s*(?:d|deposit)'
deposit_pattern = r'(?:^|\b)(?:d(?:eposit)?|\bdeposit\b)\s*-\s*(\d{4})|\b(\d{4})\s*(?:d(?:eposit)?|\bdeposit\b)'

#contact_pattern = r'(\+?\d{2,4}[\s-]?)?\d{10}'  # Improved phone number pattern
contact_pattern = r'(?:(?:\+?\d{2,4}[\s-]?)?\d{5}[\s-]?\d{5})'

# Iterate over each entry to extract the details
for entry in entries:
    lines = entry.strip().split("\n")
    # print(lines)
    
    # Initialize variables to store details
    bike, duration, location, amount, deposit, contact_number = None, None, None, None, None, None
    
    # Extract bike details using regex pattern
    details = ", ".join(lines[:])
    bike_match = re.search(bike_pattern, details, re.IGNORECASE)
    # print(details)

    if bike_match:
        bike = bike_match.group(1)
        
        # Extract duration
        duration_match = re.search(duration_pattern, details, re.IGNORECASE)
        duration = duration_match.group(1) if duration_match else None
        
        # Extract amount
        amount_match = re.search(amount_pattern, details, re.IGNORECASE)
        amount = amount_match.group(1) if amount_match else None
        # Extract deposit
        # deposit_match = re.search(deposit_pattern, details, re.IGNORECASE)
        # print(deposit_match)
        # deposit = deposit_match.group(1) if deposit_match else None
        # print(deposit)

        deposit_match = re.search(deposit_pattern, details, re.IGNORECASE)
        if deposit_match:
            # Extract the deposit amount from the matched groups
            deposit = deposit_match.group(1) or deposit_match.group(2)
        else:
            deposit = None

        # print(deposit)

        contact_match = re.search(contact_pattern, details)
        # print(contact_match)
        contact_number = contact_match.group() if contact_match else None
        # print(contact_number)

        # location_match = re.search(location_pattern, details, re.IGNORECASE)
        # if location_match:
        #     # Extract the location match from the matched groups
        #     location = location.group(1) or deposlocation_matchit_match.group(2)
        # else:
        #     location = None

        # Extract location
        location_match = re.search(location_pattern, details, re.IGNORECASE)
        # location = location_match.group(1) if location_match else None
        if location_match:
            location = location_match.group(0)
        else:
            location = None
    
    # Extract customer contact number
    # contact_match = re.search(contact_pattern, details)
    # contact_number = contact_match.group() if contact_match else None
    
    rows.append({"S.No": len(rows) + 1, "Owner": "Kavi" if "Kavi" in entry else "Chandru", 
                 "Name": None, "Contact": contact_number,
                 "Bike": bike, "Duration": duration, "Deposit": deposit , 
                 "Amount": amount, "Location": location})

# Create a DataFrame from the rows
df = pd.DataFrame(rows)

# Print the DataFrame
# print(df)

columns_to_check = ['Name', 'Contact', 'Bike', 'Duration', 'Amount', 'Location']

# Remove rows with empty values in specified columns
df_cleaned = df.dropna(subset=columns_to_check, how='all')

# Print the cleaned DataFrame
print(df_cleaned)

# phone_number_count = df[df['Contact'].notnull()].shape[0]
# print("Number of entries with phone number:", phone_number_count)

# phone_number_counts = df['Contact'].value_counts()

# print("Number of unique phone numbers with multiple entries:")
# print(phone_number_counts)


# Print DataFrame in tabular format
print(tabulate(df_cleaned, headers='keys', tablefmt='fancy_grid'))