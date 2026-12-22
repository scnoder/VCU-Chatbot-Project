content = input("Enter the content to save: ")

with open('questionData.txt', 'a') as file:
    file.write(content + "\n")

file.close()