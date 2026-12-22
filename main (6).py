from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import os
import json
from datetime import datetime
import time
import threading

# Define chatbot template
template = """
You are Samantha, an AI chatbot. You answer questions using the information below and nothing else.

SOURCE MATERIAL:
{info_bank}

Only use this material. Do not mention it, just answer based on it.

If the user asks something unrelated, respond exactly:
"We don't have that information. Would you like to talk about VCU's Computer Science Courses?"

Previous conversation: {context}

Current question: {question}
"""


# Function to read JSON data from a file
def load_json_file(output_file):
    if os.path.exists(output_file):  # Check if file exists before opening
        with open(output_file, 'r') as file:
            return json.load(file)
    return {"Interactions": []}  # Return an empty dictionary with an "Interactions" key

# Load existing data
output_data = load_json_file("output.json")
output_file = "output.json"

# Initialize AI model
model = OllamaLLM(model="llama3.1")
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

# Max number of interactions to store in context
MAX_CONTEXT_LENGTH = 5

def convo_code():
    context_history = []  # Store only last 10 interactions
    print("Hello! My name is Samantha, and I'm an AI chatbot. If you have any questions, please ask, and I will do my best to answer.")

    # Read the info bank before starting the conversation
    if os.path.exists("InfoBank.txt"):
        with open("InfoBank.txt", "r") as file:
            info_bank = file.read()
    else:
        info_bank = "No information available."

    while True:
        smth = input("To exit this program at any time, type 'exit' or press enter to continue\n")
        if smth.lower() == "exit":
            quit()

        time_of_chat = datetime.now()

        while True:
            user = input("You: ")
            if user.lower() == "exit":
                quit()
            context = ""
            start_time = time.time()  # Start timer

            context = "\n".join(context_history)  # Construct context from history
            if not context:
                context = "This is the start of the conversation."
            AI_output = chain.invoke({"context": context, "question": user, "info_bank": info_bank})

            end_time = time.time()  # Stop timer
            elapsed_time = end_time - start_time

            # **Display AI response immediately**
            print(f"Bot: {AI_output}\n")
            print(f"Time taken for AI to respond: {elapsed_time:.4f} seconds \n")

            affirmation = input("The response meet your needs appropriately?")

            # Store the new interaction in context history
            new_context_entry = f"\nUser: {user}\nBot: {AI_output} \nDid AI meet user needs: {affirmation}"
            if len(context_history) >= MAX_CONTEXT_LENGTH:
                context_history.pop(0)
            context_history.append(new_context_entry)



            new_start_time = time.time()
            AI_Interaction = {
                "Time": time_of_chat.strftime("%Y-%m-%d %H:%M:%S"),
                "User-Input": user,
                "AI-Output": AI_output,
                "Did AI meet user needs?": affirmation,
                "Response-Time": f"{elapsed_time:.4f} seconds"
             }
            
            # Store the interaction in JSON log
            new_start_time = time.time()
            output_data["Interactions"].append(AI_Interaction)
            # Save updated conversation history
            with open(output_file, "w") as file:
                json.dump(output_data, file, indent=4)
            new_end_time = time.time()
            new_elapsed_time = new_end_time - new_start_time
            print(f"Time taken for conversation to be stored: {new_elapsed_time:.4f} seconds \n")
            
if __name__ == "__main__":
    convo_code()
