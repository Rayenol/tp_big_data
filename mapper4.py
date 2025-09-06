import sys
import re

def mapper():
    for line in sys.stdin:
        words = re.sub(r'[^\w\s]', '', line.strip().lower()).split()  # Remove punctuation & lowercase
        for word in words:
            sorted_word = ''.join(sorted(word))  # Sort characters
            print("{}\t{}".format(sorted_word, word))  # Using .format()

if __name__ == "__main__":
    mapper()
