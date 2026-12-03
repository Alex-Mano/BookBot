def get_word_count(book_text):
    return len(book_text.split())

def get_letter_count(book_text:str) -> dict[str, int]:
    book_text = book_text.lower()
    letter_count : dict[str, int] = {}
    for word in book_text:
        for letter in word:
            if letter not in letter_count:
                letter_count[letter] = 1
            else: 
                letter_count[letter] += 1
    
    return letter_count

def sort_on(letter_count: tuple[str,int]) -> int:
    return letter_count[1]

def chars_dict_to_sorted_list(letter_count: dict[str,int]) -> list[tuple[str,int]]:
    my_list: list[tuple[str,int]] = []
    for letter in letter_count:
        my_list.append((letter, letter_count[letter]))

    sorted_list = sorted(my_list,key=sort_on, reverse=True)
    return sorted_list
