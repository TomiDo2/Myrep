import string

Text = "Python is fun, and Python is powerful!"

Text = str.lower(Text)
clean_text = "".join(char for char in Text if char not in string.punctuation)
words = clean_text.split()
#print(word)

def count_word(words):
    freq = {}
    for word in words:
        if word in freq:
            freq[word] += 1
        else:
            freq[word] = 1

    return freq
#print(count_word(words))

def most_frequent(freq: dict[str, int]):
    highest_count = 0
    most_common_word = ""

    for word in freq:
        if freq[word] > highest_count:
            highest_count = freq[word]
            most_common_word = word

    return most_common_word


# Count the words
frequency = count_word(words)

# Print the frequency dictionary
#print("Word frequency:", frequency)

# Print the most frequent word
M = most_frequent(frequency)
print("Most frequent word:", most_frequent(frequency), frequency[M])