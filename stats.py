def get_num_words(book):
    words = book.split()
    return len(words)

def get_char_dict(book):
    char_dict = {}
    book = book.lower()
    for char in book:
        if char in char_dict:
            char_dict[char] += 1
        else:
            char_dict[char] = 1
    return char_dict

def sort_on(item):
    return item["num"]

def get_char_stats(char_dict):
    char_stats = []
    for char, num in char_dict.items():
        char_stats.append({"char": char, "num": num})
    char_stats.sort(reverse=True, key=sort_on)
    return char_stats
