import string

def count_word_occurrences(filename):
    word_count = {}
    try:
        with open(filename, 'r') as file:
            for line in file:
                words = line.split()
                for word in words:
                    word = word.strip(string.punctuation).lower()
                    word_count[word] = word_count.get(word, 0) + 1
    except FileNotFoundError:
        print("File not found. Please make sure the file exists.")
        return None
    return word_count


def display_word_count(word_counts):
    sorted_word_counts = sorted(word_counts.items(), key=lambda x: x[0].lower())
    for word, count in sorted_word_counts:
        print(f"{word}: {count}")


while True:
    filename = input("Enter the filename: ")
    word_count = count_word_occurrences(filename)
    
    if word_count:  
        display_word_count(word_count)
        break
    else:
        choice = input("Do you want to enter another filename? (Yes/No): ").lower()
        if choice != 'yes':
            break
