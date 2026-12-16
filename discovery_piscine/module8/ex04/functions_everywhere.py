#!/usr/bin/env python3
import sys
def shrink(text):
    print(text[:8])


def enlarge(text):
    print(text + ("Z" * (8 - len(text))))



word = sys.argv[1:]
if not word:
    print("none")

for arg in word:
    length = len(arg)
    if length > 8:
        shrink(arg)
    elif length < 8:
        enlarge(arg)
    else:
        print(arg)