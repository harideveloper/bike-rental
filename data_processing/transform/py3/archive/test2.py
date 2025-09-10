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

# Define regex patterns to extract bike details
bike_pattern = r'(\d+)\s+(scooty|Vespa|Fesino|Fasino)'

# Iterate over each search string
for index, search_string in enumerate(search_strings, start=1):
    # Split the input text based on the search string
    entries = input_text.split(search_string)[1:]

    # Iterate over each entry to extract the details
    for entry in entries:
        lines = entry.strip().split("\n")
        bike_info = lines[1:5]  # Extract lines containing bike details
        bike_details = ", ".join(bike_info)
        
        # Extract bike details using regex pattern
        match = re.search(bike_pattern, bike_details, re.IGNORECASE)
        if match:
            bikes = ", ".join(match.groups())
        else:
            bikes = None
        
        details = ", ".join(lines[5:])  # Extract the remaining details
        
        rows.append({"S.No": len(rows) + 1, "Owner": f"Kavi" if index == 1 else "Chandru", "Bikes": bikes, "Details": details})

# Create a DataFrame from the rows
df = pd.DataFrame(rows)

# Print the DataFrame
print(df)
