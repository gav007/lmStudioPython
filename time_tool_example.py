import requests
import datetime


# The rule that tells Gemma when to ask for the tool
prompt = "You are Charlie. If the user asks for the time, do not guess. Reply with exactly: TOOL: get_time"


# The tool: our script can see the clock, Gemma can't
def get_time():
    return datetime.datetime.now().strftime("%H:%M")


# Send a message to Gemma and get the reply back
def ask_gemma(message, memory):
    response = requests.post(
        "http://localhost:1234/api/v1/chat",
        json={
            "model": "google/gemma-4-e2b",
            "input": message,
            "system_prompt": prompt,
            "reasoning": "off",
            "previous_response_id": memory
        }
    )
    return response.json()


# STEP 1: You ask a question
question = input(">> ")

data = ask_gemma(question, None)
answer = data["output"][0]["content"]
memory = data["response_id"]

print("Gemma said:", answer)


# STEP 2: Did Gemma write a tool order?
if "TOOL: get_time" in answer:

    # STEP 3: Our script does the work
    time_now = get_time()
    print("Script ran get_time() and got:", time_now)

    # STEP 4: Hand the result back to Gemma
    data = ask_gemma("The tool answered: " + time_now + ". Now tell the user the time in a friendly sentence.", memory)
    answer = data["output"][0]["content"]

    print("Charlie:", answer)
