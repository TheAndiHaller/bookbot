import sys

from stats import count_words, count_characters, char_count_report

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = count_words(text)
    char_count = count_characters(text)
    char_list = char_count_report(char_count)

    print(f"============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print(f"----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print(f"--------- Character Count -------")
    for c in char_list:
        name = c["name"]
        num = c["num"]
        print(f"{name}: {num}")
    print(f"============= END ===============")

main()