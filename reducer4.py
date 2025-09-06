import sys

current_key = None
anagrams = []

def flush():
    """Print the accumulated anagram group"""
    if current_key and anagrams:
        print("{}\t{}".format(current_key, anagrams))  # Using .format()

for line in sys.stdin:
    sorted_word, original_word = line.strip().split('\t')

    if sorted_word != current_key:
        flush()  # Print previous key before switching
        current_key = sorted_word
        anagrams = [original_word]
    else:
        anagrams.append(original_word)

flush()  # Print last group
