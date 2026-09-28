

#get text from user
    #ask user to enter a paragraph
    #store the paragraph in a variable
user_input = input("Enter a paragraph of text:  ")

#count words
    #split the text into individual words (word list)
word_list = user_input.split()
# count how many words
word_count = len(word_list)

#count sentences
    #count how many periods or exclamation marks or question marks are in the text
    #(fuuu wha about Mr. ?)
    #abbreviations and quoted dialogue can make its count inaccurate.
count_period = user_input.count(".")
count_exclamation = user_input.count("!")
count_question = user_input.count("?")

count_sentences = count_period + count_exclamation + count_question
    #
#count characters
    #count how many characters are in the text, including spaces and punctuation 
    # (Mr. case tho?)
character_count = len(user_input)


#find longest word
     #use word list
     #find the one with the most characters
longest_word = word_list[0]
i = 0
while len(word_list) > i:
    if len(word_list[i].strip(",.!?")) > len(longest_word.strip(",.!?")):
        longest_word = word_list[i].strip(",.!?")
    i = i + 1


#find most common words
    #use word list
    #count how many times each word appears
lower_word_list = word_list.copy()


common_word = lower_word_list[0]
common_words_list = []

i = 0

while i < len(lower_word_list):
    lower_word_list[i] = lower_word_list[i].lower()
    i += 1

i = 0
while len(lower_word_list) > i:
    if lower_word_list.count(lower_word_list[i]) > lower_word_list.count(common_word):
        common_word = lower_word_list[i]
        common_words_list.clear()
        
        common_words_list.append(common_word)
        
    elif lower_word_list.count(lower_word_list[i]) == lower_word_list.count(common_word):
        if common_words_list.count(lower_word_list[i]) == 0:
            common_words_list.append(lower_word_list[i])

    i = i + 1



#print everything neatly

print("the word count for your paragraph is: ", word_count)

print("the sentence count is: ", count_sentences)

print("the character count is: ", character_count)

print("the longest word is: ", longest_word)

print("the most common word is: ", common_word)

print("the most common words: ", common_words_list)
