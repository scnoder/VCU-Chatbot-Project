import requests # library that makes it easier to perform requests from HTTP websites
from bs4 import BeautifulSoup # library and module that makes it easier to 'scrape' the website to gather data

def scraper(url): # searches or 'scrapes' information from the assigned url
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    courses = [] 

    for block in soup.find_all("div", id = "textcontainer"): # seaches 'scrapes' the website's HTML code for <div> tags with the class "courseblock"
        description = block.find("p").text.strip() # takes the course title by looking at the <p> tags with the class "courseblocktitle" in the <div> tag
        list_items = block.find("li").text.strip() # tTakes the course description by looking at the <p> tags with the class "courseblockdesc" in the <div> tag
        courses.append({"description": description, "list_items": list_items}) # appends the course title and course description to the list courses
        
    return courses # returns unfiltered data as a list of dictionaries


def searchCourses(input): # searches for a course based on user input
    results = [] 

    for course in allCourses: # goes through all the scraped courses and searches a course
        if input.lower() in course["list_items"].lower() or input.lower() in course["description"].lower(): # checks if the input is in the course title or course description
            results.append(course) # appends the course to the results list

    return results # returns filtered data as a list of dictionaries


def outputBSSoftware(input, file):

    txt = open(file, "a") # opens the inputted file and adds it to 'append' mode so that it can be editted
    if (input == "bye"): # when the user inputs 'bye'
        txt = open(file, "w")
        txt.write("") # write to the file and empty string so that everything gets erased
        txt.close() # save and close the file
        quit() # quit out of Python
    else:
        for item in searchCourses(input): # searchCourses returns a list so this code essentially means 'for each index in the list returned by searchCourses'
            list_items = item["list_items"] # takes the values under the key 'title' and stores it in the variable title
            description = item["description"] # takes the values under the key 'description' and stores it in the variable description
            txt.write(list_items) # writes everything in the title variable to the txt file
            txt.write("\n")
            txt.write(description) # writes everything in the description variable to the txt file
            txt.write("\n---------------------------------------------------------------\n\n")

        txt.close()


allCourses = scraper("https://bulletin.vcu.edu/undergraduate/engineering/computer-science/computer-science-bs-concentration-software-engineering/") # searches 'scrapes' both the URLs and stores the data