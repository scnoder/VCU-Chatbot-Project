import requests # library that makes it easier to perform requests from HTTP websites
from bs4 import BeautifulSoup # library and module that makes it easier to 'scrape' the website to gather data

def scraper(url): # searches or 'scrapes' information from the assigned url
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    courses = [] 

    for block in soup.find_all("div", class_ = "courseblock"): # seaches 'scrapes' the website's HTML code for <div> tags with the class "courseblock"
        title = block.find("p", class_ = "courseblocktitle").text.strip() # takes the course title by looking at the <p> tags with the class "courseblocktitle" in the <div> tag
        description = block.find("p", class_ = "courseblockdesc").text.strip() # tTakes the course description by looking at the <p> tags with the class "courseblockdesc" in the <div> tag
        courses.append({"title": title, "description": description}) # appends the course title and course description to the list courses
        
    return courses # returns unfiltered data as a list of dictionaries


def searchCourses(input): # searches for a course based on user input
    results = [] 

    for course in allCourses: # goes through all the scraped courses and searches a course
        if input.lower() in course["title"].lower() or input.lower() in course["description"].lower(): # checks if the input is in the course title or course description
            results.append(course) # appends the course to the results list

    return results # returns filtered data as a list of dictionaries


def output(input, file):

    txt = open(file, "a") # opens the inputted file and adds it to 'append' mode so that it can be editted
    if (input == "bye"): # when the user inputs 'bye'
        txt = open(file, "w")
        txt.write("") # write to the file and empty string so that everything gets erased
        txt.close() # save and close the file
        quit() # quit out of Python
    else:
        for item in searchCourses(input): # searchCourses returns a list so this code essentially means 'for each index in the list returned by searchCourses'
            title = item["title"] # takes the values under the key 'title' and stores it in the variable title
            description = item["description"] # takes the values under the key 'description' and stores it in the variable description
            txt.write(title) # writes everything in the title variable to the txt file
            txt.write("\n")
            txt.write(description) # writes everything in the description variable to the txt file
            txt.write("\n---------------------------------------------------------------\n\n")

        txt.close()


allCourses = scraper("https://bulletin.vcu.edu/azcourses/cmsc/") # earches 'scrapes' both the URLs and stores the data




##################################################################################
    
# not using this function since it is not needed
# kept it just in case
def chatbot(): # The chatbot function that makes the chatbot chat
    print("Hello")

    # returnedString = ""
    
    while True: # Goes infinitely almost
        userInput = input("User: ")
        matchingCourses = searchCourses(userInput) # Runs the function to search the user's input
        if userInput.lower() in ["bye"]: # Checks if the user types in 'exit' to end the loop
            # returnedString = "Goodbye"
            print("Goodbye")
            break # Ends the while loop
        if matchingCourses: # Checks the results list that got returned in the searchCourses function
            # returnedString = "\nFound:" # Prints that the item has been found
            print("\nFound:")
            for course in matchingCourses: # For each course in the results list returned
                # returnedString = f"{course['title']}" # Prints the course title from the returned list
                # returnedString = f"{course['description']}" # Prints the course description for the returned list
                print(f"\n{course['title']}") # Prints the course title from the returned list
                print(f"{course['description']}") # Prints the course description for the returned list
        else:
            # returnedString = "\nCouldn't find any results matching the input"
            print("\nCouldn't find any results matching the input")

    # print(returnedString)
    # return returnedString