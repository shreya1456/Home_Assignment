"""Write a function key_value(sentence) that takes a sentence as input and returns a dictionary showing how many times each character (excluding spaces) occurs"""

def key_value(sentence):
    freq = {}
    for char in sentence:
        if char != " ":
            freq[char] = freq.get(char, 0) + 1
    return freq

sentence = input("Enter a sentence: ")
print(key_value(sentence))