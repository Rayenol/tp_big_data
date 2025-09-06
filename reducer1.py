import sys
from collections import defaultdict

word_count = defaultdict(int)

for line in sys.stdin:
    line = line.strip()
    if "\t" in line:  # Ensure the input is tab-separated
        try:
            word, count = line.split("\t", 1)  # Use , 1 to prevent unexpected splits
            count = int(count.strip())  # Strip spaces and convert count
            word_count[word] += count
        except ValueError:
            continue  # Skip malformed lines

# Print the final word counts using .format()
for word, total_count in word_count.items():
    print("{}\t{}".format(word, total_count))
