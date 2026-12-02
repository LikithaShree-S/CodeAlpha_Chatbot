from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Predefined chatbot questions and answers
responses = {
    "hello": "Hello! Welcome to our chatbot.",
    "hi": "Hi! How can I help you?",
    "how are you": "I am doing great! How can I help you?",
    "what is your name": "I am your website chatbot.",
    "services": "We provide software development and cloud services.",
    "products": "We offer different products and services. Please contact our team for details.",
    "pricing": "Please contact our team to know about our pricing.",
    "contact": "You can contact us through our contact page.",
    "location": "Please visit our website to know our location.",
    "working hours": "Our team is available during regular business hours.",
    "support": "I am here to help! Please tell me your question.",
    "thank you": "You're welcome!",
    "bye": "Goodbye! Have a nice day."
}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    user_message = data.get("message", "").lower().strip()

    reply = responses.get(
        user_message,
        "Sorry, I don't understand. Please ask another question."
    )

    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)