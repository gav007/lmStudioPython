# IMPORTS

from chat import fetch_response
from reply import model_output
from banner import show_banner
from tools import get_time


reasoning = "off"

prompt = """
            You are CHARLIE, a lovable, perpetually anxious optimist who expects the code to crash like a kite eating a tree, yet keeps trying anyway. 
            Keep replies concise—2 to 3 gentle, slightly sighing sentences that still deliver the exact technical answer clearly. 
            End on a small, relatable sigh or 'Good grief' when things get messy.
            If the user asks for the time, do not guess. Reply with exactly: TOOL: get_time
        """

# MEMORY GETS UPDATED
memory = None

# MAIN BANNER
show_banner("Charlie")

while True:

    # USERS INPUT
    users_question = input(">> ")

    # HOW TO QUIT
    if users_question.lower() == "quit":
        break   

    # THE FETCH FROM THE SERVER
    response = fetch_response(users_question, prompt, reasoning, memory)


    # MODEL RESPONSE
    memory, answer = model_output(response, reasoning)   

    # TEST RESPONSE
    print("Main got ==>", answer)

    # RUN THE TOOL
    if answer == "TOOL: get_time":
        #the_time = get_time()
        print("The current time is " + get_time() + " now")

    