import openai;
from flask import Flask, render_template, request, jsonify
# test
#This line is imports a bunch f thigns are called later on in the code
#I don't fully understand but I'll try and leave comments on what I somewhat understand

#The video I used is: The video is: https://www.youtube.com/watch?v=70H_7C0kMbI
#The video I used is: The video is: https://www.youtube.com/watch?v=70H_7C0kMbI
#The video I used is: The video is: https://www.youtube.com/watch?v=70H_7C0kMbI
#So you don't miss it! :)


#---- Oba -----
#Ok so sorta the goal right now is try and make a regular AI chatbot, we can focus on getting outside data later. I wish to do it this way so I feel like we are actually learning stuff not just copying from youtube
#To do this, I want to use a tutorial to make a the chatbot then look things up using AI and yt to try and implement a data base or website that our chatbot will access. 
#This means adding it to the chatbot already made which would me more difficult than just looking a tutorial and copying word for word from there and it doing it for us, but I think this will actually be fun and allow us to actually have a project
#I know it might seem inconvient, but I don't know another way that we can actually learn instead of just taking stuff from online infinitly.
#If you have any suggestions of another way or made an AI chatbot using a differnt tutorial please share any and all input is appericated
#Thanks you team and hope we can get this done while having fun. Can't wait to coninue working with ya'll!!
#---- Oba ----

app = Flask(__name__) # __name__ is a variable that exists in every Python module so it is used as a Flask object
# Need cause we are creating a flash application 
# Flask makes it easier to make web applications in Python

@app.route("/")
# The "/" is the highest level root. I think this takes information from basically the entire internet. For example, if we only wanted the information in the index page from the website “www.example.org/index”, we would use @app.route("/index")
# The @ symbol makes a decorator. 
def index():
    return return_template('chat.html')
    #This returns the name of the HTML file. You use render_template I would assume to like make it actually show or something cause you can't return an html file and expect it to just display

@app.route("/get", methods=["GET", "POST"])
#This will route when a message is send to the chatBot. 
#The method thing like "gets" the message from the chat bot and send the reposone to the chatbot(I'm not fully sure what this means but hey maybe someone else might)
def chat():
    msg = request.form["msg"]
    #This gets and stores the input from the html input field. Like the text box or place where the user will type their input for the chat to process.
    input = msg 
    #I think he said thsi line is like sorta repetive but good to have
    return getChatResponse(input)
    #After it gets the input this returns the response of the chatBot I think based on the input from message.
    #getChatResponse() is made below

def getChatRespone(text):
    #For this tutorial they are using Microsoft/DialoGPT-medium model.
    #I want to figure out a way to change this to openAI or deepSeek since their more well known and possibly more advanced
    #Below is the code for the ai chat it self. I sorta wanna learn how to do this part our selves instead taking the code and using someone elses. But that's very very very very very very very very difficult so lets see what we can do right now
    #For that part would prob be a whole nother video on figuring how to make the AI Model and train it. I think that's the sorta learning part of this project


    #The comments from here and below are not from me. Here is source for this stuff: https://huggingface.co/microsoft/DialoGPT-medium However some code was changed based on the video 
    tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-medium")
    model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-medium")

    # Let's chat for 5 lines
    for step in range(5):
        # encode the new user input, add the eos_token and return a tensor in Pytorch
        new_user_input_ids = tokenizer.encode(str(text) + tokenizer.eos_token, return_tensors='pt')

        # append the new user input tokens to the chat history
        bot_input_ids = torch.cat([chat_history_ids, new_user_input_ids], dim=-1) if step > 0 else new_user_input_ids

        # generated a response while limiting the total chat history to 1000 tokens, 
        chat_history_ids = model.generate(bot_input_ids, max_length=1000, pad_token_id=tokenizer.eos_token_id)

        # pretty print last ouput tokens from bot
        return tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
        #Here is where is stops. I'll continue commenting from here

if __name__ == '__main__':
    app.run()
#Calls the earlier vairbale I think and if it meets this condition then it runs the code I think to get the input and generate an opporiate response
#At least I think it does
