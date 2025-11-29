import datetime


#chatbot memory::

##dictionary of response 



responses={

    "hi":"hello bro",
    "how are you?":"i am fine bro, what about you ?",
    "what is your name?":"i am a chatbot bro",
    "bye":"bye bro, take care !",
    "default":"sorry i dont understand",
    "who are you?":"i am a chatbot bro",
    "what is your purpose?":"i am here to help you bro",
    "what is your favorite color?":"i dont have any favorite color bro",
    "what is your favorite food?":"i dont have any favorite food bro",
    "what is your favorite movie?":"i dont have any favorite movie bro",
    "what is your favorite book?":"i dont have any favorite book bro",
    "what is your favorite music?":"i dont have any favorite music bro",
    "what is your favorite sport?":"i dont have any favorite sport bro",
    "what is your favorite animal?":"i dont have any favorite animal bro",
    "what is your favorite city?":"i dont have any favorite city bro",
    "what is your favorite country?":"i dont have any favorite country bro",
    "what is your favorite language?":"i dont have any favorite language bro",
    "what is your favorite framework?":"i dont have any favorite framework bro",
    "what is your favorite library?":"i dont have any favorite library bro",
    "what is your favorite platform?":"i dont have any favorite platform bro",
    "what is your favorite editor?":"i dont have any favorite editor bro",
    "what is your favorite IDE?":"i dont have any favorite IDE bro",
    "what is your favorite debugger?":"i dont have any favorite debugger bro",
    "what is your favorite compiler?":"i dont have any favorite compiler bro",
    "what is your favorite linker?":"i dont have any favorite linker bro",
    "happy":"glad to hear that bro",
    "sad":"sorry to hear that bro",
    "angry":"sorry to hear that bro",
    "tired":"sorry to hear that bro",
    "bored":"sorry to hear that bro",
    "hungry":"sorry to hear that bro",
    "thirsty":"sorry to hear that bro",
    "Love you":"love you too bro"







}

#take user input
def getResponseOfBot(userQuestion):
     userQuestion=userQuestion.lower()
     for eachKey in responses.keys():
         if eachKey==userQuestion:
             return responses[eachKey]
     return responses["default"]

