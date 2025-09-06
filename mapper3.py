import csv
from datetime import datetime

# Open the input CSV file
with open('Nigeria.csv', mode='r') as file:
    reader = csv.reader(file)
    
    # Skip the header row if it exists
    header = next(reader)

    # Print the header to check column names (for debugging)
    print("Header:", header)

    # Initialize a list to store the mapped results
    results = []
    
    # Loop through the rows in the CSV
    for row in reader:
        event_type = row[header.index('EVENT_TYPE')]  # Updated column name
        event_date = row[header.index('EVENT_DATE')]  # Updated column name
        location = row[header.index('LOCATION')]     # Updated column name

        # Filter for events where the event_type contains the word 'regains'
        if 'regains' in event_type.lower():
            # Convert event_date to yyyy-mm-dd format
            event_date = datetime.strptime(event_date, "%m/%d/%y")
            formatted_date = event_date.strftime("%Y-%m-%d")
            
            # Append the location and formatted event date to results
            results.append((location, formatted_date))
    
    # Output the mapped data (location, formatted date)
    for location, date in results:
        print("{}\t{}".format(location, date))
