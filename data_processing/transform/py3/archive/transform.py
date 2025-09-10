import re

input_text = """
8/11/23, 13:40 - Messages and calls are end-to-end encrypted. No one outside of this chat, not even WhatsApp, can read or listen to them. Tap to learn more.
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
Serenity beach
8/12/23, 07:44 - Kavi: +917289967099
8/12/23, 08:24 - Kavi: +918851135815
Mastero
3 days
2000 deposit
8/12/23, 09:20 - Kavi: Wind bliss
Black activa
Maroon Jupiter
8/13/23, 07:53 - Kavi: 7795397522
2 days
Shivaraj Jupiter
8/13/23, 14:04 - Kavi: +917708211072
Access
8/14/23, 20:30 - Chandru: You deleted this message
8/14/23, 20:30 - Chandru: Booking from 19th
 2 days
 3 scooty 
+918939363615
Auro Resort
8/14/23, 21:49 - Chandru: Adv.500 Received
8/15/23, 16:14 - Chandru: SS grand Hotel
4 days 
Maroon Jupiter
Adv.1500
9949267960
8/15/23, 16:17 - Chandru: Grand pacific hotel 
2 days
Dio, facino, sivaraj Jupiter
7008636435
8884555085
8/15/23, 16:20 - Chandru: University
3 days
Katt.Activa
9832298477
8/17/23, 05:57 - Kavi: Ostel
2 days
Dio,facino, A.jupiter
Adv.2500
+919972882808
8884441256
8/17/23, 06:00 - Kavi: Guest Ramya
3 days
Black activa, Access
Adv.1000
+918886200552
8/17/23, 07:06 - Kavi: Yesterday
8/17/23, 12:55 - Kavi: 8056133451
Siva Raj Jupiter
3 days
1500 d
300 per day
White pearl residence
8/17/23, 20:00 - Kavi: +919619234274
Vespa
8/19/23, 10:51 - Kavi: Tea road
1 or 2 days
Black activa
Adv .1000
9886211134
8/19/23, 13:33 - Kavi: Dio
Misty ocean
5days
2000 d
300 per day
8/19/23, 13:34 - Kavi: Maroon Jupiter
Vana vilas
8/20/23, 09:25 - Kavi: +919365068904
8/22/23, 13:45 - Kavi: +918826477763
9/2/23, 08:12 - Chandru: +919810611054
Kadal gh
Vespa
9/10/23, 12:53 - Kavi: +918860795621
9/16/23, 13:02 - Chandru: +918097812456
9/16/23, 19:46 - Kavi: 9340200636
9/22/23, 08:42 - Kavi: +919080519622
9/28/23, 20:17 - Chandru: +91 98105 31844
Heritage Hotel - CMC
Dio 2 days
9/29/23, 12:35 - Chandru: Deposit - 1500
500 per day
9/29/23, 12:37 - Chandru: 9052302229
7993972372
Fascino 
2 days
Deposit - 1500
500 per day
9/29/23, 13:10 - Kavi: 9732868292
8017627157
Jupiter
TN activa
Access 
Siv Jupiter
D 6000
1400 rent
9/29/23, 13:14 - Kavi: 3 days
9/29/23, 14:24 - Kavi: +919921277798
Blue Activa
1500 d
500 per day
2 days
9/29/23, 14:26 - Chandru: 8500867242
7893559411
9/29/23, 14:28 - Chandru: Deposit 3000 
Raj G.H
450 Per day
9/29/23, 14:51 - Chandru: <Media omitted>
9/29/23, 14:51 - Chandru: Insurance PY01CF6917
9/29/23, 15:04 - Chandru: <Media omitted>
9/29/23, 15:05 - Chandru: Insurance PY01CT3407
9/29/23, 15:45 - Kavi: 9445689222
Kadal 
1000 d
500 rent
9/30/23, 08:23 - Kavi: +917888209001
9/30/23, 08:28 - Kavi: +917888209001
8603805215
Maroon Jupiter and K.Activa
3 days 
5000 deposit
700 per day
10/2/23, 09:43 - Chandru: 8277682768
10/2/23, 20:04 - Kavi: +918319442775
10/3/23, 15:49 - Kavi: 8870434158
10/10/23, 13:33 - Kavi: +917012533313
K activa
250 per day
1500 d
6 days
10/10/23, 17:42 - Chandru: +918527573914
M.jupiter
300 per day 
2000 deposit
7 days
"""

# Define the regex pattern to match locations
location_pattern = r'(?i)\b(?:at|in)\s+(?:the\s+)?([\w\s]+)'

# Find all matches of locations in the input text
locations = re.findall(location_pattern, input_text)

# Print the identified locations
print("Identified locations:")
for location in locations:
    print(location)
