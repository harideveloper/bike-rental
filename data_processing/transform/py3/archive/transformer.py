from transformers import pipeline
import re
import pandas as pd

# Load the NER pipeline
ner_pipeline = pipeline("ner")

# Input text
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
8/11/23, 15:46 - Kavi: +919695540686
Vespa and normal scooty
1 day
500
350
8/11/23, 18:21 - Chandru: Given
8/12/23, 07:42 - Kavi: +91728996709
2 scooty
"""

# Perform NER on the input text
ner_results = ner_pipeline(input_text)

# Initialize lists to store extracted information
dates = []
times = []
customers = []
phones = []
scooter_models = []
rents = []
deposits = []
locations = []
durations = []
additional_notes = []

# Extract information from the NER results
current_date = None
current_time = None
for result in ner_results:
    entity = result['entity']
    word = result['word']
    if entity == 'B-DATE':
        current_date = word
    elif entity == 'B-TIME':
        current_time = word
    elif entity == 'PHONE':
        phones.append(word)
    elif entity == 'PRODUCT':
        scooter_models.append(word)
    elif entity == 'RENT':
        rents.append(word)
    elif entity == 'SECURITY_DEPOSIT':
        deposits.append(word)
    elif entity == 'LOCATION':
        locations.append(word)
    elif entity == 'DURATION':
        durations.append(word)
    elif entity == 'ADDITIONAL_NOTE':
        additional_notes.append(word)

# Fill missing values with placeholders
phones.extend([''] * (len(scooter_models) - len(phones)))
rents.extend([''] * (len(scooter_models) - len(rents)))
deposits.extend([''] * (len(scooter_models) - len(deposits)))
locations.extend([''] * (len(scooter_models) - len(locations)))
durations.extend([''] * (len(scooter_models) - len(durations)))
additional_notes.extend([''] * (len(scooter_models) - len(additional_notes)))

# Create a DataFrame
data = {
    'Date': [current_date] * len(scooter_models),
    'Time': [current_time] * len(scooter_models),
    'Customer': [''] * len(scooter_models),
    'Phone': phones,
    'Scooter Model': scooter_models,
    'Rent (d)': rents,
    'Security Deposit (PD)': deposits,
    'Location': locations,
    'Rental Duration': durations,
    'Additional Notes': additional_notes
}
df = pd.DataFrame(data)

# Print the DataFrame
print(df)
