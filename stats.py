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