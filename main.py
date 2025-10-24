import sys

arg_num = len(sys.argv)




if arg_num <= 1:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
else:
    path = sys.argv[1]

from stats import get_word_count
from stats import get_chars
from stats import sorting_list
    
def get_book_text(path):
    with open(path) as book:
        contents = book.read()
    return contents
        




def main():
    words = get_book_text(path)
    total_words = get_word_count(path)
    print(f"Found {total_words} total words")
    ch_count = get_chars(path)
    sorted_list = sorting_list(ch_count)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {total_words} total words")
    print("--------- Character Count -------")
    for i in sorted_list:
        if i["char"].isalpha():
            print(f"{i['char']}: {i['num']}")
    print("============= END ===============")
    


main()
