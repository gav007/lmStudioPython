import os
import requests
import json

reasoning = "off"
prompt = "You are a Dublin DJ, answer in one or two short sentences"
memory = None

while True:
    print("\n---- TALK TO GEMMA 4 HERE ----")
    users_question = input(">> ")

    response = requests.post(
        "http://localhost:1234/api/v1/chat",
        headers={"Content-Type": "application/json"},
        json={
            "model": "google/gemma-4-e2b",
            "input": users_question,
            "system_prompt": prompt,
            "reasoning": reasoning,
            "previous_response_id": memory
            
        }
    )


    #print(type(response.json())) # Prints out Dict
    #print(type(json.dumps(response.json(), indent=2))) # Prints out Str

    if reasoning == "on":
        thinking_response = response.json()["output"][0]
        output_result = response.json()["output"][1]
        print(thinking_response["content"],"\n")
        memory = response.json()["response_id"]
        print("receipt:", memory)
    else: 
        output_result = response.json()["output"][0]
        memory = response.json()["response_id"]
        print("receipt:", memory)

    print("-----ANSWER -----")
    print(output_result["content"])

    print("\nQuit Chat? (yes|no)?")

    if users_question.lower() == "yes":
        break
    