import sys 
from stats import get_word_count, get_letter_count, chars_dict_to_sorted_list

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents

def print_report(book_path: str, word_count: int, ordered_letter_count: list[tuple[str,int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for letter_count in ordered_letter_count:
        if letter_count[0].isalpha():
            print(f"{letter_count[0]}: {letter_count[1]}")
    print("============= END ===============")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_word_count = get_word_count(get_book_text(book_path))
    book_text = get_book_text(book_path)
    letter_count = get_letter_count(book_text)
    book_ordered_letter_count = chars_dict_to_sorted_list(letter_count)

    print_report(book_path=book_path, word_count=book_word_count, ordered_letter_count=book_ordered_letter_count)


main()