# IMPORTS
import re
from chat import fetch_response
from reply import model_output
from banner import show_banner
from tools import get_time, tools
from prompt import prompt, add_tools

# REGEX PATTERN SEARCH FOR TOOLS: (WHAT TOOL?)
search_term = r"TOOL:\s*(\w+)"
PATTERN = re.compile(search_term)

# TOGGLES THE REASONING
reasoning = "off"

# RETURNS A STR WITH THE MODELS PROMPT
prompt = prompt()

# MEMORY GETS UPDATED
memory = None

# MAIN BANNER
show_banner("Charlie")

# BUILDS THE PROMPT WITH TOOLS APPENDED
prompt = add_tools(prompt)

#print(prompt)

while True:

    # USERS INPUT
    users_question = input(">> ")

    # HOW TO QUIT
    if users_question.lower() == "quit":
        break   

    # THE FETCH FROM THE SERVER
    response = fetch_response(users_question, prompt, reasoning, memory)

    # MODEL RESPONSE WITH THE ANSWER AND A MEMORY TOKEN
    memory, answer = model_output(response, reasoning)   

    # TEST RESPONSE
    #print("Main got ==>", answer)


    x = re.search(PATTERN, answer)
    if x:
        tool_response = "The Tool Answered: "
        tool_key = x.group(1)
        run_command = tools[tool_key]["run"]
        result = run_command()
        tool_response = tool_response + result +" Now tell the user in a friendly sentence"
        response = fetch_response(tool_response, prompt, reasoning, memory)
        memory, answer = model_output(response, reasoning) 

    
    print(answer)
    print()


    # # RUN THE TOOL
    # if answer == "TOOL: get_time":
    #     #the_time = get_time()
    #     print("The current time is " + get_time() + " now")

    