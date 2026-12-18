# Architecture options for a local AI app

Written 17 Dec 2026, so I can see the range of choices, not just the one we picked.
★ = what this project uses now.

## 1. The brain: what runs the model

- ★ LM Studio: easy app with a screen, has a local server built in.
  Con: the app has to be open for your script to work.
- Ollama: runs quietly in the background, one command to get a model, huge model library.
  Con: no screen, everything is typed commands.
- llama-cpp-python: loads the model file inside your own Python code, so no separate server.
  Con: fiddly to install on Windows, and new models can lag behind.
- Cloud API (Claude, OpenAI): much smarter and faster.
  Con: costs money per message, and your data leaves the laptop.

## 2. Memory: how it remembers the chat

- ★ Receipt (previous_response_id): LM Studio stores the chat, you hand back a receipt.
  Con: only works with LM Studio, and you can't see or edit what it remembers.
- History list: your Python keeps a list of every message and sends it all each time.
  Pro: works with every AI service, and you control it. Con: the list grows, so you
  eventually have to trim it to fit the model's limit (the "context window").
- Long-term memory (a vector database, also called RAG): remembers facts across days.
  Con: more moving parts. A later project.

## 3. Tools: how the model asks for things

- ★ Text rule + regex: the model writes "TOOL: get_time" and your script spots it.
  Pro: you see every step. Con: small models wobble (extra chat, missing spaces).
- JSON output: the model writes a small JSON object instead.
  Pro: easy to read with the json library. Con: it can still add chatty text around it.
- Structured output: you give LM Studio a JSON template and it forces the model to fit it.
  Pro: no wobble at all.
- Native tool calling: the standard way, and models are trained for it.
  Pro: most reliable. Con: hides some of the workings you've now learned by hand.

## 4. Frameworks: ready-made glue

- ★ None (plain Python): you learn how every part works.
  Con: you write everything yourself.
- LangChain: lots of ready-made parts (memory, tools, documents).
  Con: heavy, lots of layers to learn, and it changes often.
- LlamaIndex: best at "chat with my documents".
  Con: narrower than LangChain.
- Small agent libraries (like smolagents): short code you can read.
  Con: fewer features.

## 5. The face: what the user sees

- ★ Terminal: simplest. Con: plain, and only on this laptop.
- Streamlit: a chat web page using only Python, quickly.
  Con: less control over the look, and it reruns the whole script on every click.
- Gradio: similar to Streamlit, great for quick demos.
- Flask: you build the web page yourself, and learn how HTTP really works.
  Con: needs some HTML.
- FastAPI: modern and fast for building your own API.
  Con: a bit more to learn than Flask.

## 6. The server: who listens for messages

- ★ LM Studio's own server.
- Your own socket server: you learn the most, and it links to SOFT3201.
- Your own Flask or FastAPI server: HTTP is done for you.

## My suggested path

1. Swap the receipt for a history list, because it works everywhere.
2. Upgrade tools to structured output.
3. Put a Flask face on it.
4. Then try LangChain once, so you know what it saves you.
