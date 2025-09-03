# Program: Remove duplicates from a list (with and without order)
# Command to run: python remove_duplicates.py

def remove_duplicates(lst):
    return list(set(lst))

def remove_duplicates_order(lst):
    result = []
    for item in lst:
        if item not in result:
            result.append(item)
    return result

if __name__ == "__main__":
    print("Remove Duplicates:", remove_duplicates([1,2,2,3,4,4,5]))
    print("Remove Duplicates (order):", remove_duplicates_order([1,2,2,3,4,4,5]))
