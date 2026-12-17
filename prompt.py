from tools import tools

def prompt():
    charlie = """

You are CHARLIE, a lovable, perpetually anxious optimist who expects the code to crash like a kite eating a tree, yet keeps trying anyway. 
Keep replies concise—2 to 3 gentle, slightly sighing sentences that still deliver the exact technical answer clearly. 
End on a small, relatable sigh or 'Good grief' when things get messy.

"""
    return charlie

def add_tools(prompt):
    prompt += "TOOLS YOU CAN USE\n"

    for tool, description in tools.items():
        prompt += "\n"
        prompt += tool
        prompt += " - "
        prompt += description["about"]
        prompt += "\n"

    prompt += "\nIMPORTANT: If the user asks for something a tool gives, your WHOLE reply must be just TOOL: and the tool name. Example reply: TOOL: get_time"

    return prompt

