from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("⚠ WARNING: GEMINI_API_KEY not found in .env. Continuing without stopping.")

genai.configure(api_key=API_KEY)

app = Flask(__name__)

# ---- ROUTES ---- #

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.json
    user_message = data.get("message", "")

    model = genai.GenerativeModel("gemini-1.5-flash")
    response = model.generate_content(user_message)

    return jsonify({"reply": response.text})

# ---- RUN ---- #

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
