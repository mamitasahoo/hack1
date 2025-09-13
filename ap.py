# app.py
from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)

# Backend advice functions
def savings_advice():
    return (
        "💰 Savings Guidance:\n"
        "1. Aim to save at least 20% of your monthly income.\n"
        "2. Build an emergency fund covering 3–6 months of expenses.\n"
        "3. Use high-yield savings accounts or fixed deposits for better returns.\n"
        "4. Automate your savings to stay consistent."
    )

def tax_advice():
    return (
        "📊 Tax Guidance:\n"
        "1. Keep track of your income and eligible deductions.\n"
        "2. Invest in tax-saving instruments like PPF, ELSS, or NPS.\n"
        "3. Claim deductions for insurance premiums, medical expenses, and education loans.\n"
        "4. File your taxes on time to avoid penalties."
    )

def investment_advice():
    return (
        "📈 Investment Guidance:\n"
        "1. Diversify your portfolio across assets like stocks, bonds, and real estate.\n"
        "2. Understand your risk tolerance before investing.\n"
        "3. Consider long-term goals rather than short-term gains.\n"
        "4. Regularly review and rebalance your investments."
    )

# Serve the frontend HTML
@app.route('/')
def index():
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <title>FinanceBot - Personal Finance Chatbot</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f4f7f6;
                color: #333;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }
            .chat-container {
                background-color: #fff;
                width: 400px;
                border-radius: 10px;
                box-shadow: 0 4px 8px rgba(0,0,0,0.1);
                overflow: hidden;
                display: flex;
                flex-direction: column;
            }
            .header {
                background-color: #4CAF50;
                color: #fff;
                padding: 20px;
                text-align: center;
                font-size: 1.5em;
            }
            .messages {
                padding: 20px;
                height: 300px;
                overflow-y: auto;
                border-bottom: 1px solid #ddd;
                flex-grow: 1;
            }
            .input-area {
                display: flex;
                padding: 10px;
                background-color: #fafafa;
                justify-content: space-around;
            }
            .input-area button {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px 15px;
                cursor: pointer;
                border-radius: 5px;
                font-weight: bold;
            }
            .message {
                margin-bottom: 15px;
                max-width: 80%;
            }
            .bot {
                background-color: #e1f5e1;
                padding: 10px;
                border-radius: 10px;
                white-space: pre-line;
            }
            .user {
                text-align: right;
            }
            .user .bot {
                background-color: #cce5ff;
            }
        </style>
    </head>
    <body>
        <div class="chat-container">
            <div class="header">FinanceBot 🤖</div>
            <div class="messages" id="messages">
                <div class="message bot">Hi! I can guide you with savings, taxes, and investments. Choose below:</div>
            </div>
            <div class="input-area">
                <button onclick="send('savings')">Savings</button>
                <button onclick="send('taxes')">Taxes</button>
                <button onclick="send('investments')">Investments</button>
            </div>
        </div>

        <script>
            const messagesDiv = document.getElementById('messages');

            function addMessage(text, sender) {
                const messageDiv = document.createElement('div');
                messageDiv.classList.add('message', sender);
                const bubble = document.createElement('div');
                bubble.classList.add('bot');
                bubble.innerText = text;
                messageDiv.appendChild(bubble);
                messagesDiv.appendChild(messageDiv);
                messagesDiv.scrollTop = messagesDiv.scrollHeight;
            }

            function send(choice) {
                addMessage(choice.charAt(0).toUpperCase() + choice.slice(1), 'user');

                fetch('/get_advice', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({topic: choice})
                })
                .then(response => response.json())
                .then(data => {
                    addMessage(data.advice, 'bot');
                })
                .catch(err => {
                    addMessage("Sorry, something went wrong.", 'bot');
                    console.error(err);
                });
            }
        </script>
    </body>
    </html>
    """
    return render_template_string(html)

# Backend API endpoint to get advice
@app.route('/get_advice', methods=['POST'])
def get_advice():
    data = request.get_json()
    topic = data.get("topic", "").lower()

    if topic == "savings":
        advice = savings_advice()
    elif topic == "taxes":
        advice = tax_advice()
    elif topic == "investments":
        advice = investment_advice()
    else:
        advice = "Sorry, I don't understand that topic."

    return jsonify({"advice": advice})


if __name__ == '__main__':
    app.run(debug=True)