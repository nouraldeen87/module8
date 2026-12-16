#!/usr/bin/env python3
import sys
def downcase_it(word):
    return word.lower()
text=sys.argv[1:]
for i in text:
    print(i.lower())
