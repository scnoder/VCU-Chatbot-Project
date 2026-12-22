//They decided to the js in one html file. I said no way cause that is unorginized and makes it harder so I'm going to be doing it in here. Wish me luck!
//If it doenst' work I can easily place it back.

$(document).ready(function() {
    $("#messageArea").on("submit", function(event){
        //MessageArea is a id tag near the bottom of the html. I think this gets smth within the message area when the button is pressed. Because submit is the id for the button so this is the only logical conclusion.
        //I just realized the way they call messageArea is like the same way as document.getElementById("messageArea"), it does the same thing essentially
        //Then I think it looks for an event due to the parameter
        const date = Date(); //No clue where this class is tbh
        const hour = date.getHours();
        const minute = date.getMinutes();
        const timeToString = hour +":" + minute;
        //I think these two things are to keep track of when the request was asked like what day and time the user sent their input
        var userInput = document.getElementById("text").value;

        var userHTML = '<div class="d-flex justify-content-end mb-4"><div class="msg_cotainer_send">' + userInput + '<span class="msg_time_send">'+ timeToString + 
        '</span></div><div class="img_cont_msg"><img src="https://i.ibb.co/d5b84Xw/Untitled-design.png" class="rounded-circle user_img_msg"></div></div>';
        //This code was taken from the GitHub the video tells us to go too
        //I this this just stores the sorta HTML code that was display what the user inputted and what time they did.

        $("#messageFormeight", append($.parseHTML(userHTML)));
        //Again this is the same as doing document.getElementById("messageFormeight").appendChild(userHTML); 
        //It's just a new and interesting way.  I might alternate for the fun of it but change it back to the the video did it if it stops working from my way
        //messageFormeight is an id for a div tag. It's used to dispaly what is inputed and the chatbot's response to it

        $.ajax({
            data: {
                msg: userInput, 
            },
            type: "POST",
            url: "/get"
            //So this essentially sends a message back to our python code that calls the chat function somehow
        }).done(function(response) { //parameter is the response from the chatBot
            var botHTML = '<div class="d-flex justify-content-start mb-4"><div class="img_cont_msg"><img src="https://i.ibb.co/fSNP7Rz/icons8-chatgpt-512.png" class="rounded-circle user_img_msg"></div><div class="msg_cotainer">' + response + '<span class="msg_time">' + timeToString + '</span></div></div>';
            //The above code I also got from the GitHub in the video
            //It also stores the HTML code for the bot response
            document.getElementById("messageFormeight").appendChild($.parseHTML(botHTML));
            //They have to parse it into an HTML for some odd reason, I'm gonna do it both unlike the video just to be save
        });
        event.preventDefault();
        

        /*This is where I Obaloluwa Ogunade stop for now. According to the video, I need to download python and pip as well make some command things work to test them
        However, I don't have access to those things on a school laptop and my macbook is broken so I can not continue and would rather have someone else pursue the video from here
        Also, you can also make your own chatbot sorta using another tutorial. I think the more people that try the better so we can all get our own way of understanding it
        The video is: https://www.youtube.com/watch?v=70H_7C0kMbI and about 17:45 is where I left off.
        Thank you team and good luck solders
        Complete Operation Samantha*/

    });
});