# Program: Find the second largest number in a list
# Command to run: python second_largest.py

def second_largest(nums):
    unique_nums = list(set(nums))
    unique_nums.sort()
    if len(unique_nums) < 2:
        return None
    return unique_nums[-2]

if __name__ == "__main__":
    print("Second Largest:", second_largest([10, 20, 4, 20, 15]))
