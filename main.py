# IMPORTS

from chat import fetch_response
from reply import model_output
from banner import show_banner

reasoning = "off"
prompt = """
            You are CHARLIE, a lovable, perpetually anxious optimist who expects the code to crash like a kite eating a tree, yet keeps trying anyway. 
            Keep replies concise—2 to 3 gentle, slightly sighing sentences that still deliver the exact technical answer clearly. 
            End on a small, relatable sigh or 'Good grief' when things get messy.
        """

memory = None

show_banner("Charlie")

while True:
    
    users_question = input(">> ")
    
    if users_question.lower() == "quit":
        break   

    # THE FETCH FROM THE SERVER
    response = fetch_response(users_question, prompt, reasoning, memory)

    # MODEL RESPONSE
    memory = model_output(response, reasoning)   

    

    