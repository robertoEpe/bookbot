import sys
from stats import get_char_stats, get_num_words, get_char_dict


def get_book_text(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        book = f.read()
    return book


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)

    num_words = get_num_words(book_text)
    char_dict = get_char_dict(book_text)
    char_stats = get_char_stats(char_dict)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for item in char_stats:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main()