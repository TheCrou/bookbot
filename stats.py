dict_to_sort = {}

def sort_on(item):
    return item["num"]

def get_word_count(path):
    count = 0
    with open(path) as book:
        contents = book.read()
        count = len(contents.split())
    return count



def get_chars(path):
    with open(path) as book:
        counts = {}
        contents = book.read()
        lowercase = contents.lower()
        for ch in lowercase:
            if ch not in counts:
                counts[ch] = 0
                counts[ch] += 1
            else:
                counts[ch] += 1
        return counts



def sorting_list(dict_to_sort):
    d_list = []
    for char, num in dict_to_sort.items():
        d_items = {"char":char , "num":num}
        d_list.append(d_items)
    d_list.sort(reverse = True, key = sort_on)
    return d_list

    



