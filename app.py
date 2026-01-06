from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/recommend', methods=['POST'])

@app.route('/recommend', methods=['POST'])
def recommend():
    user_text = request.form['user_text']
    event = request.form['event']
    weather = request.form['weather']

    # Chatbot-style AI logic
    if event == "Office" and weather == "Hot":
        reply = "Go for a light formal shirt with breathable trousers."
    elif event == "Party" and weather == "Cold":
        reply = "A dark outfit with a jacket would be perfect for the party."
    elif event == "College":
        reply = "Casual jeans with a hoodie would suit college life."
    else:
        reply = "A comfortable outfit matching the event and weather is recommended."

    chatbot_reply = f"Based on your request '{user_text}', my AI suggests: {reply}"

    return render_template("index.html", result=chatbot_reply)

if __name__ == "__main__":
    app.run(debug=True)

