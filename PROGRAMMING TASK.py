# Task 1 - Word Frequency Counter

# Take paragraph input
text = input("Enter a paragraph: ")

# Convert text to lowercase and split into words
words = text.lower().split()

# Create a dictionary (HashMap) to store word frequencies
freq = {}

for word in words:
    # Remove punctuation
    word = word.strip(".,!?;:()[]{}\"'")
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

# Sort words by frequency in descending order
sorted_words = sorted(freq.items(), key=lambda x: x[1], reverse=True)

# Print top 3 most frequent words
print("\nTop 3 most frequent words:")
for i in range(min(3, len(sorted_words))):
    print(f"{sorted_words[i][0]}: {sorted_words[i][1]} times")
