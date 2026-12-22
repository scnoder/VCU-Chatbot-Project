from ScrapingCMSC import * # takes everything from the file specified
# from ScrapingBulletin import * # takes everything from the files

from yake import KeywordExtractor # https://www.geeksforgeeks.org/keyword-extraction-methods-in-nlp/
# from file_name import *

keywordextractor = KeywordExtractor() # creates an instance variable

userData = open("user.txt", "a") # opens the file in write mode but doesn't override the entire file
question = input("User: ") # user input
userData.write(question + "\n") # writes the user input to the userData txt file

keywords = keywordextractor.extract_keywords(question) # takes out keywords and stores them as an array in keywords

keyword_list = [keyword[0].lower() for keyword in keywords]  # Convert words to lowercase for consistency

unique_keywords = [] #Creates a blank X
for word in keyword_list: #For each keyword in the original list
    if not any(word in longer_word for longer_word in unique_keywords):  #If there is a longer version of that keyword
        unique_keywords.append(word) #Append that keyword

if "bye" in keyword_list or "exit" in keyword_list: #Searches the keywords to see if the user types bye or exit
    open("websiteData.txt", "w").close()  # Clears the file
    print("Goodbye") #Prints goodbye if the user types bye or exit
    userData.close() #Closes the user's data if the user says types bye or exit
    quit()  # Exit the program

else:
    for keyword in unique_keywords:
        output(keyword, "websiteData.txt") # function is taken and run from ScrapingCMSC.py
        # output(input, file)
        print(keyword)

# run AI function

userData.close() # saves everything in the userData files and closes it safely




   
