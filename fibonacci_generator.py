# Program: Fibonacci numbers using generator
# Command to run: python fibonacci_generator.py

def fibonacci_generator(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

if __name__ == "__main__":
    print("Fibonacci Generator:", list(fibonacci_generator(6)))
