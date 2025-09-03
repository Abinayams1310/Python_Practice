# Program: Count word frequency in a string
# Command to run: python word_frequency.py

def word_frequency(text):
    words = text.split()
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq

if __name__ == "__main__":
    print("Word Frequency:", word_frequency("this is a test this is"))
