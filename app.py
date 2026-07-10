from flask import Flask, render_template, request, jsonify
from chatbot import RuleBasedChatbot
app = Flask(__name__)
bot = RuleBasedChatbot()
@app.route("/")
def index():
    # Package rules to display them on the dashboard on page load
    rules_list = []
    for r in bot.rules:
        rules_list.append({
            "intent": r["intent"],
            "patterns": r["patterns"],
            "description": r["description"]
        })
    return render_template("index.html", rules=rules_list)
@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json or {}
    message = data.get("message", "")
    if not message.strip():
        return jsonify({"error": "Message is empty"}), 400
    
    response_data = bot.get_response(message)
    return jsonify(response_data)
if __name__ == "__main__":
    app.run(debug=True, port=5001)
