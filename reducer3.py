from collections import defaultdict
import sys

# Initialize a dictionary to group the dates by location
grouped_data = defaultdict(list)

# Read the mapped data from standard input (assuming it's passed in as input)
for line in sys.stdin:
    # Split each line by tab to get location and date
    line = line.strip()
    if line:
        # Ensure there are exactly two elements when splitting by tab
        parts = line.split('\t')
        if len(parts) == 2:
            location, date = parts
            grouped_data[location].append(date)
        else:
            # Handle lines that don't have exactly two values
            continue

# Sort the dates for each location and print them
for location, dates in grouped_data.items():
    dates.sort()
    for date in dates:
        print("Location: {}\tDate: {}".format(location, date))
