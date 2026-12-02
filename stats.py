def get_word_count(book_text):
    return len(book_text.split())

def get_letter_count(book_text:str) -> dict[str, int]:
    book_text = book_text.lower()
    letter_count : dict[str, int] = {}
    for word in book_text:
        for letter in word:
            counter = 1
            if letter not in letter_count:
                letter_count[letter] = counter
            else: 
                letter_count[letter] += 1
    
    return letter_count


