def split_text(text):
    text = text.replace(",", "").replace(".", "").replace("!", "").replace("?", "")
    words = text.split()
    return words

def count_words(words): 
    return len(words)

def most_frequent_word(words):
    word_count = {}
    for word in words:
        word_lower = word.lower()
        if word_lower in word_count:
            word_count[word_lower] += 1
        else:
            word_count[word_lower] = 1
    most_frequent = max(word_count, key=word_count.get)
    return most_frequent, word_count[most_frequent]

if __name__ == "__main__":
    text = input("Enter a short paragraph (2-3 sentences): ")
    words = split_text(text)
    
    total_words = count_words(words)
    print(f"Total number of words: {total_words}")
    
    most_frequent, frequency = most_frequent_word(words)
    print(f"The most frequent word is '{most_frequent}' with a frequency of {frequency}.")
