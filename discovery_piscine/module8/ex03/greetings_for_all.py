#!/usr/bin/env python3
def greetings(name):
    if name is None:
        print("noble stranger")
    elif isinstance(name, str) and name.isalpha():
        print(f"Hello, {name}.")
    elif isinstance(name, int) and not isinstance(name, bool):
        print("Error! It was not a name")
    else:
        print("noble stranger")


greetings("Alexandra")
greetings("Wil")
greetings("")
greetings(42)