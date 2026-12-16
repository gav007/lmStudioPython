import os
import requests
import json

reasoning = "on"

while True:

    users_question = input(">> ")

    response = requests.post(
        "http://localhost:1234/api/v1/chat",
        headers={"Content-Type": "application/json"},
        json={
            "model": "google/gemma-4-e2b",
            "input": users_question,
            "reasoning": reasoning
            
        }
    )


    #print(type(response.json())) # Prints out Dict
    #print(type(json.dumps(response.json(), indent=2))) # Prints out Str

    if reasoning == "on":
        thinking_response = response.json()["output"][0]
        output_result = response.json()["output"][1]
        print(thinking_response["content"],"\n")
    else: 
        output_result = response.json()["output"][0]

    print("-----ANSWER -----")
    print(output_result["content"])

    print("\nQuit Chat? (yes|no)?")
    quit_chat = input(">> ")

    if quit_chat.lower() == "yes":
        break
    