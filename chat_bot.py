# simple rule based chatbot assistance

import random  # Import the random module to choose random responses
import re      # Import the re (regular expressions) module for pattern matching

# Dictionary containing different chatbot intents and their patterns/responses
interns={  
         "greetings":{# Intent for greeting messages
           "patterns":["hello","hi","hey","howdy","hola"],  # Words to detect greetings
             "responses":["Hello","Hi there!:","Hey!","Howdy!"] # Words to detect greetings
    },
    "goodbyes":{
             "patternes":["bye","goodbye","see you","later"],
            "responses":["Goodbye!","See you later!","Take care!"]
    },
    "thanks":{
        "patterns":["thanks","thank you","appreciate it"],
        "responses":["You're welcome!","No problem!","Happy to help!","Anytime!"]
    },
    "questions":{
        "how are you":["I'am fine,thank you!","Doing great,what about you?"],
        "what's your name":["I'm Siri. What's your name?"],
        "what can you do":["I can chat with you, help answer questions, and even solve math problems!"]
    }
}      

def match_intent(user_input): # Function to match user input to an intent
    
    for question,responses in interns["questions"].items():  #First check question
        if question in user_input.lower():
            return random.choice(responses)
        
    for intern ,intent_data in interns.items():#then check pattern based intents
        if isinstance(intent_data,dict) and "patterns" in intent_data:  # Ensure the key has "patterns"
            for pattern in intent_data["patterns"]:
                if re.search(pattern,user_input,re.IGNORECASE):  # Search for the pattern in user input (case-insensitive)
                    return random.choice(intent_data["responses"])   # Pick and return a random response
            
    return None
def get_response(user_input):
    matched_intent=match_intent(user_input)
    
    if matched_intent:
        return matched_intent
    else:
        return "I didn't quite understand that.Could you please try asking something else?"         
def chatbot():
    print("Chatbot: Hi! I am Siri. How can i assist you today?")        
    while True: 
        user_input=input("You:")
        if "bye" in user_input.lower(): 
            print("Chatbot:Goodbye!")
            break
        response=get_response(user_input)
        print("Chatbot:",response)

if __name__ == "__main__":
    chatbot()
