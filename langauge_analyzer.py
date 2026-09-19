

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
count_period = user_input.count(".")
count_exclamation = user_input.count("!")
count_question = user_input.count("?")

count_sentences = count_period + count_exclamation + count_question
    #
#count characters
    #count how many characters are in the text, including spaces and punctuation 
    # (Mr. case tho?)

#find longest word
     #use word list
     #find the one with the most characters

#find most common words
    #use word list
    #count how many times each word appears

#print everything neatly

print("the word count for your paragraph is: ", word_count)

print("the sentence count is: ", count_sentences)