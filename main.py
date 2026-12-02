from stats import get_word_count, get_letter_count

frankenstein_path = "/Users/alexandrumanolache/Documents/BootDev/BookBot/books/frankenstein.txt"

def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents
    

def main():
    word_count = get_word_count(get_book_text(frankenstein_path))
    book_text = get_book_text(frankenstein_path)
    print(f"Found {word_count} total words")
 

    letter_count = get_letter_count(book_text)
    print(letter_count)

main()