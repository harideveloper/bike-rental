import re

def extract_bike_rentals(text):
  """
  Extracts bike rental details from a WhatsApp chat transcript.

  Args:
      text: The text of the WhatsApp chat transcript.

  Returns:
      A list of dictionaries, where each dictionary represents a bike rental
      with details like phone number, bike details, duration, deposit, etc.
  """

  # Define regular expressions for capturing rental information
  phone_regex = r"\+\d{12}"
  bike_details_regex = r"(.*?)(?=[\d\s+d])"  # Capture details before deposit
  duration_regex = r"\d+ (?:days|day)"
  deposit_regex = r"\d+d"
  advance_regex = r"\d+ (?:Adv|advance) (?:received|recvd)"

  # Initialize list to store extracted rentals
  rentals = []

  # Loop through each line of the chat transcript
  for line in text.splitlines():
    # Extract phone number (assuming single per message)
    phone_match = re.search(phone_regex, line)
    phone_number = phone_match.group(0) if phone_match else None

    # Extract bike details
    bike_details_match = re.search(bike_details_regex, line)
    bike_details = bike_details_match.group(1) if bike_details_match else None

    # Extract other details (assuming details are grouped in a single message)
    if any([phone_match, bike_details_match]):
      # Extract duration
      duration_match = re.search(duration_regex, line)
      duration = duration_match.group(0) if duration_match else None

      # Extract deposit
      deposit_match = re.search(deposit_regex, line)
      deposit = deposit_match.group(0)[:-1] if deposit_match else None  # Remove "d"

      # Extract advance payment (if present)
      advance_match = re.search(advance_regex, line)
      advance = advance_match.group(0)[:-8] if advance_match else None  # Remove " Adv received"

      # Create a dictionary for this rental and append it to the list
      rental = {
          "Phone Number": phone_number,
          "Bike Details": bike_details,
          "Duration": duration,
          "Deposit": deposit,
          "Advance": advance
      }
      rentals.append(rental)

  return rentals

# Sample text
text = """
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
... (other chat messages)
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

# Extract and print the rentals in a table format
rentals = extract_bike_rentals(text)
for rental in rentals:
  # Access elements only if the rental exists (using get method or if statement)
  phone_number = rental.get("Phone Number")
  bike_details = rental.get("Bike Details")
  duration = rental.get("Duration")
  deposit = rental.get("Deposit")
  advance = rental.get("Advance")

  # Use f-string for formatting
  print(f"{phone_number:<25} {bike_details:<25} {duration:<15} {deposit:<15} {advance:<15}")

