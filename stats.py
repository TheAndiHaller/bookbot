def count_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    lowered_text = text.lower()
    char_dict = {}

    for c in lowered_text:
        if c not in char_dict:
            char_dict[c] = 0
        char_dict[c] += 1

    return char_dict

def sort_on(items):
    return items["num"]

def char_count_report(char_dict):
    alpha_list = []

    for c in char_dict:
        if c.isalpha():
            alpha_list.append({"name": c, "num": char_dict[c]}) 

    alpha_list.sort(reverse=True, key=sort_on)

    return alpha_list