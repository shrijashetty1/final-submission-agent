from flask import Flask, request, jsonify
import os
import google.generativeai as genai

app = Flask(__name__)

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

@app.route("/summarize", methods=["POST"])
def summarize():
    data = request.get_json()
    text = data.get("text", "")

    response = model.generate_content(
        f"Summarize this text in 2 lines:\n{text}"
    )

    return jsonify({
        "summary": response.text
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)