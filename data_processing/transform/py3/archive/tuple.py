import pandas as pd
import re

input_text = """
8/11/23, 13:40 - Kavi created group "Bike rent"
8/11/23, 13:40 - Kavi added you
8/11/23, 13:41 - Kavi: +919242047177
Fesino
Blue tick
4 days
1500 d
300
500
8/11/23, 13:42 - You're now an admin
8/11/23, 13:43 - You changed the group name from "Bike rent" to "Bike Rental Details"
8/11/23, 13:44 - Chandru: <Media omitted>
8/11/23, 13:44 - Chandru: <Media omitted>
8/11/23, 13:44 - Chandru: <Media omitted>
8/11/23, 13:44 - Chandru: Car documents 👆🏻
8/11/23, 14:04 - Chandru: Booking date: Sunday 11am - Tuesday 11am 

Name: Venkatesh Prabhu
Contact No: +91 77084 50802

Adv: 500 Received
8/11/23, 14:23 - Kavi: +91 94092 82652
2 scooty
13 n 14th
500 per day
500 adv received...
"""

# Define the search strings
search_strings = ["- Kavi:", "- Chandru:"]

# Initialize an empty list to store the rows
rows = []

# Define regular expressions to extract details
bike_pattern = re.compile(r'(\d+)\s+(scooty|Vespa|Fesino|Fasino)')
duration_pattern = re.compile(r'(\d+)\s+days?')
rent_pattern = re.compile(r'(\d+)\s+per\s+day')
deposit_pattern = re.compile(r'(\d+) d')
name_pattern = re.compile(r'Name: (.+)')
phone_pattern = re.compile(r'\+\d{2}\s?\d{5}\s?\d{5}')

# Iterate over each search string
for index, search_string in enumerate(search_strings, start=1):
    # Split the input text based on the search string
    entries = input_text.split(search_string)[1:]

    # Iterate over each entry to extract the details
    for entry in entries:
        lines = entry.strip().split("\n")
        details = ", ".join(lines[1:])
        
        # Initialize variables for each detail
        bike = duration = rent = deposit = name = phone = ""
        
        # Extract bike details
        bike_match = bike_pattern.search(details)
        if bike_match:
            bike = bike_match.group(2)
        
        # Extract rental duration
        duration_match = duration_pattern.search(details)
        if duration_match:
            duration = duration_match.group(1)
        
        # Extract rent amount
        rent_match = rent_pattern.search(details)
        if rent_match:
            rent = rent_match.group(1)
        
        # Extract rental deposit
        deposit_match = deposit_pattern.search(details)
        if deposit_match:
            deposit = deposit_match.group(1)
        
        # Extract customer name
        name_match = name_pattern.search(details)
        if name_match:
            name = name_match.group(1)
        
        # Extract customer phone number
        phone_match = phone_pattern.search(details)
        if phone_match:
            phone = phone_match.group()
        
        rows.append({"S.No": len(rows) + 1, "Owner": f"Kavi" if index == 1 else "Chandru", 
                     "Bike": bike, "Rental Duration": duration, "Rent Amount": rent, 
                     "Rental Deposit": deposit, "Customer Name": name, "Customer Phone Number": phone})

# Create a DataFrame from the rows
df = pd.DataFrame(rows)

# Print the DataFrame
print(df)
