#!/usr/bin/env python3
def add_one(value):
    value = value + 1
    return value

number = 10
print(f"Before calling add_one: {number}")
add_one(number)
print(f"After calling add_one (ignoring return value): {number}")
