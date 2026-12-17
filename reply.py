def model_output(response, reasoning):
    output = response.json()["output"]
    memory = response.json()["response_id"]

    print(output)
    # Look at each part, and print it based on its type
    for part in output:

        if part["type"] == "reasoning" and reasoning == "on":
            print("")
            print("--- Thinking ---")
            print(part["content"])

        if part["type"] == "message":
            answer = part["content"]
            print("")
            print("Charlie:")
            print(part["content"])

    print("")
    print("------------------------------")

    return memory, answer
