from flask import Flask, request, render_template_string
import json, os, random
import wikipediaapi  # reliable Wikipedia library

app = Flask(__name__)

MEMORY_FILE = "memory.json"

# Load memory or create empty
if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as f:
        try:
            memory = json.load(f)
        except:
            memory = {}
else:
    memory = {}

# Predefined chat responses
responses = {
    "hello": ["Hi!", "Hello there!", "Hey 👋"],
    "how are you": ["I'm doing fine.", "All systems running.", "Pretty good!"],
    "your name": ["I'm Mini-AI.", "Call me Mini-AI."],
    "bye": ["Goodbye!", "See you later!"]
}

# Save memory to file
def save_memory():
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

# Initialize Wikipedia API
import wikipediaapi

wiki_wiki = wikipediaapi.Wikipedia(
    language='en',
    extract_format=wikipediaapi.ExtractFormat.WIKI,
    user_agent='MiniAI/1.0 (contact:edward.potter.stewart@gmail.com)'
)
    language='en',
    extract_format=wikipediaapi.ExtractFormat.WIKI,
    user_agent='MiniAI/1.0 (contact: your-email@example.com)'
)

# Search Wikipedia
def web_search(query):
    page = wiki_wiki.page(query)
    if page.exists():
        # Return first 500 characters as summary
        text = page.text[:500]
        # Clean up extra whitespace
        return ' '.join(text.split()) + "..."
    else:
        return "Sorry, I couldn't find a clear answer online."

# Get AI response
def get_response(user_input):
    user_input_lower = user_input.lower()

    # Check memory first
    for key in memory:
        if key in user_input_lower:
            return memory[key]

    # Check predefined responses
    for key, possible_responses in responses.items():
        if key in user_input_lower:
            return random.choice(possible_responses)

    # Search online
    result = web_search(user_input)
    memory[user_input_lower] = result
    save_memory()
    return result

# HTML template
HTML = '''
<!doctype html>
<html>
<head>
<title>Mini-AI Web Chat</title>
</head>
<body>
<h2>Mini-AI Web Chat</h2>
<form method="post">
<input name="msg" autofocus size="50">
<input type="submit" value="Send">
</form>
<pre>{{ chat_history }}</pre>
</body>
</html>
'''

chat_history = ""

@app.route('/', methods=['GET', 'POST'])
def chat():
    global chat_history
    response = "Advanced Mini-AI online. Type something to chat!"
    if request.method == 'POST':
        msg = request.form['msg']
        response = get_response(msg)
        chat_history += f"You: {msg}\nAI: {response}\n"
    return render_template_string(HTML, chat_history=chat_history)

if __name__ == '__main__':
    # Use port 8080 and host 0.0.0.0 so macOS can access it
    app.run(host='0.0.0.0', port=8080, debug=False)
