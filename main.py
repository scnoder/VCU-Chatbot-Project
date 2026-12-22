from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import os
import json
from datetime import datetime

template = """
Answer the questions below to the best of your abilities.
Your name is Samantha, and you are a kind and friendly chatbot.

Here is the context: {context}

Question: {question}
"""

#To make this work, in the terminal input this you first need to create an virtual enviroment and then install langchain and ollama
#To do this watch the 3rd part of this youtube video titled: "Pyhton Enviroment Set Up"
#This can be found the description of the video if you scroll of the time stamps: 3:47 - 5:35
#Set-ExecutionPolicy Unrestricted -Scope Processm 
#Then after input this: .\AIchatbot\Scripts\Activate.ps1
#I also advice that you don't run this in github, instead run it in Visual Studio Code

# Function to read JSON data from a file
def load_json_file(output_file):
    if os.path.exists(output_file):  # Check if file exists before opening
        with open(output_file, 'r') as file:
            return json.load(file)
    return {"Interactions": []}  # Return an empty dictionary with an "Interactions" key

# Load the existing data to avoid overwriting it
output_data = load_json_file("output.json")
output_file = "output.json"

model = OllamaLLM(model="llama3.1")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

def convo_code():
    context = ""  # Initialize context
    print("Hello! My name is Samantha and I'm an AI chatbot. If you have any questions, please ask, and I will do my best to answer.")

    while True:
        smth = input("To exit this program at any time, type 'exit' or press enter to continue\n")
        time_of_chat = datetime.now()

        if smth == "exit":
            quit()

        while True:
            user = input("You: ")
            if user == "exit":
                quit()

            # Get the response from the AI model
            AI_output = chain.invoke({"context": context, "question": user})
            print("Bot:" + AI_output + "\n")

            # Update the context
            context += f"\nUser: {user} /nBot: {AI_output}"

            # Store the interaction
            AI_Interaction = {
                "Time": time_of_chat.strftime("%Y-%m-%d %H:%M:%S"),
                "User-Input": user,
                "AI-Output": AI_output
            }

            output_data["Interactions"].append(AI_Interaction)

            # Save the updated data back to the file
            with open(output_file, "w") as file:
                json.dump(output_data, file, indent=4)

if __name__ == "__main__":
    convo_code()
