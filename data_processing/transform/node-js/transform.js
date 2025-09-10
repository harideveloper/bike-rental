const nlp = require('compromise');

// Sample bike rental data
const bikeRentalData = `
[05/04/2024, 15:39:43] John: +919999506211
Vespa g Jupiter
2000 d 
350 PD
Mango hill
2 days
Vespa 400
[08/04/2024, 14:39:43] Kavitha: +919999506212
Vespa g Jupiter
2000 d 
350 PD
Kadal
2 days
Vespa 400
[09/04/2024, 18:39:43] Hari: +919999506213
Activa
2000 d 
350 PD
White Sand
2 days
Vespa 400
[10/04/2024, 11:39:43] Pal New: +919999506214
Jupiter
2000 d 
350 PD
Mango hill
2 days
Vespa 400
[11/04/2024, 17:39:43] Kavitha: +919999506215
Access
2000 d 
350 PD
Auroma Guest House
2 days
Vespa 400
[12/04/2024, 21:39:43] Hari: +919999506216
Access
2000 d 
350 PD
Bliss IN
2 days
Vespa 400
`;

// Split the data into individual entries
const entries = bikeRentalData.trim().split('\n\n');

// Transform each entry
const sqlQueries = entries.map(entry => {
  // Extract relevant information using compromise
  const doc = nlp(entry);
  const date = doc.match('#Date').out('text');
  const time = doc.match('#Time').out('text');
  const sender = doc.match('#Organization').out('text');
  const phoneNumber = doc.match('Phone Number').out('text');
  const bikeModel = doc.match('Bike Model').out('text');
  const price = doc.match('Price').out('text');
  const deposit = doc.match('Deposit').out('text');
  const location = doc.match('Location').out('text');
  const rentalDuration = doc.match('Rental Duration').out('text');
  const additionalNotes = doc.match('Additional Notes').out('text');

  // Construct SQL query
  const sqlQuery = `
    INSERT INTO BikeRentals (Date, Time, Sender, PhoneNumber, BikeModel, Price, Deposit, Location, RentalDuration, AdditionalNotes)
    VALUES ('${date}', '${time}', '${sender}', '${phoneNumber}', '${bikeModel}', '${price}', '${deposit}', '${location}', '${rentalDuration}', '${additionalNotes}');
  `;
  
  return sqlQuery;
});

// Print SQL queries
sqlQueries.forEach(query => {
  console.log(query);
});
