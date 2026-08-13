import string

def open_file():
    while True:
        try:
            user_file = input("Enter the name of the file to open:\n")
            with open(user_file, "r") as f:
                text = f.read()
            break
        except FileNotFoundError:
            print(f"Could not open file {user_file}")
            print("Please try again")
            print()
    print()
    return text

def clean_words(text):
    word_list = text.split()
    stripped_list = [word.strip() for word in word_list]
    no_punc_list = []
    for word in stripped_list:
        new_word = ""
        for char in word:
            if char in string.punctuation:
                continue
            new_word += char
        no_punc_list.append(new_word)
        final_list = [word.lower() for word in no_punc_list]
    return final_list

def get_word_counts(word_list):
    count_dict = {word:word_list.count(word) for word in word_list if len(word)>3}
    return count_dict

def output_top_ten(count_dict):
    dict_list = list(count_dict.items())
    print("Most frequently used words")
    print(f"{" # ":<13}", end="")
    print(f"{"Word":^13}", end="")
    print(f"{"Freq.":>13}")
    print("="*39)
    for i in range(10):
        max_item = max(dict_list, key = lambda x: x[1])    
        dict_list.remove(max_item)
        print(f"{i+1:<13}",end="")
        print(f"{max_item[0]:^13}", end="")
        print(f"{max_item[1]:>13}")
        if len(dict_list) < 1:
            break
    print()

def output_uniques(count_dict):
    single_use = 0
    for value in count_dict.values():
        if value == 1:
            single_use += 1
    unique_words = 0
    for key in count_dict:
        if len(key) > 3:
            unique_words += 1
    print(f"There are {single_use} words that occur only once")
    print(f"There are {unique_words} unique words in the document")

    
       

if __name__ == "__main__":
    text = open_file()
    word_list = clean_words(text)
    count_dict = get_word_counts(word_list)
    output_top_ten(count_dict)
    output_uniques(count_dict)
