# Program: Reverse a string without using slicing
# Command to run: python reverse_string.py

def reverse_string(s):
    result = ""
    for char in s:
        result = char + result
    return result

if __name__ == "__main__":
    print("Reverse String:", reverse_string("hello"))
