import json
import requests

def fetch_response(users_question, prompt, reasoning, memory):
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
    return response