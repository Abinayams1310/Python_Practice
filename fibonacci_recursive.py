# Program: Fibonacci numbers using recursion
# Command to run: python fibonacci_recursive.py

def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

if __name__ == "__main__":
    print("Fibonacci Recursive:", [fibonacci_recursive(i) for i in range(6)])
