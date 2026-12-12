import cgi
from flask import Flask, request, jsonify
import random
import os

app = Flask(__name__)

choices = ["Rock", "Paper", "Scissors"]

# Game logic
def find_winner(user_choice, computer_choice):

    if user_choice == computer_choice:
        return "It's a Draw!"

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors")
        or
        (user_choice == "Paper" and computer_choice == "Rock")
        or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        return "You Win!"

    else:
        return "Computer Wins!"


# HTML, CSS and JavaScript
PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Rock Paper Scissors</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #111827;
            color: white;
            text-align: center;
            padding-top: 50px;
        }

        h1 {
            color: #38bdf8;
        }

        .choices {
            margin: 30px;
        }

        button {
            padding: 18px 25px;
            margin: 10px;
            font-size: 20px;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            background: #2563eb;
            color: white;
        }

        button:hover {
            background: #1d4ed8;
        }

        #result {
            font-size: 22px;
            margin-top: 30px;
        }

        #score {
            font-size: 20px;
            margin-top: 20px;
        }
    </style>
</head>

<body>

    <h1>Rock Paper Scissors</h1>

    <h2>Choose Your Move!</h2>

    <div class="choices">
        <button onclick="playGame('Rock')">🪨 Rock</button>

        <button onclick="playGame('Paper')">📄 Paper</button>

        <button onclick="playGame('Scissors')">✂️ Scissors</button>
    </div>

    <h2 id="result">Let's Play!</h2>

    <div id="score">
        You: 0 | Computer: 0
    </div>

    <script>

        let userScore = 0;
        let computerScore = 0;

        async function playGame(userChoice) {

            try {

                const response = await fetch("/play", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        choice: userChoice
                    })
                });

                const data = await response.json();

                if (!response.ok) {
                    document.getElementById("result").textContent =
                        data.error || "Something went wrong!";
                    return;
                }

                if (data.result === "You Win!") {
                    userScore++;
                }
                else if (data.result === "Computer Wins!") {
                    computerScore++;
                }

                document.getElementById("result").innerHTML =
                    "You: " + data.user_choice +
                    " | Computer: " + data.computer_choice +
                    "<br>" + data.result;

                document.getElementById("score").textContent =
                    "You: " + userScore +
                    " | Computer: " + computerScore;

            } catch (error) {

                document.getElementById("result").textContent =
                    "Unable to connect to server!";

            }
        }

    </script>

</body>
</html>
"""


# Home route
@app.route("/")
def home():
    return PAGE


# Game API
@app.route("/play", methods=["POST"])
def play():

    data = request.get_json(silent=True) or {}

    user_choice = data.get("choice")

    if user_choice not in choices:
        return jsonify({
            "error": "Invalid choice. Choose Rock, Paper or Scissors."
        }), 400

    computer_choice = random.choice(choices)

    result = find_winner(user_choice, computer_choice)

    return jsonify({
        "user_choice": user_choice,
        "computer_choice": computer_choice,
        "result": result
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000)),
        debug=False
    )
