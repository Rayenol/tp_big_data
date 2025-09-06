#!/usr/bin/env python3

from mrjob.job import MRJob
from mrjob.step import MRStep
import re

# Regular expression to match words
WORD_REGEXP = re.compile(r"[\w']+")

class MRWordCount(MRJob):
    def mapper(self, _, line):
        # Split each line into words
        for word in WORD_REGEXP.findall(line):
            yield (word.lower(), 1)

    def combiner(self, word, counts):
        # Sum the counts for each word locally
        yield (word, sum(counts))

    def reducer(self, word, counts):
        # Sum the counts for each word globally
        yield (word, sum(counts))

if __name__ == '__main__':
    MRWordCount.run()