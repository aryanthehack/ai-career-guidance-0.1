from flask import Flask, render_template, request, jsonify
from google import genai
import os
import json
import re
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# ==============================
# CONFIGURATION
# ==============================

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("❌ GEMINI_API_KEY not set in environment variables.")

client = genai.Client(api_key=API_KEY)

# ==============================
# ROUTES
# ==============================

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    try:
        data = request.get_json()
        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({"error": "Message is required"}), 400

        prompt = build_prompt(user_message)

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        structured_data = extract_json(response.text)

        return jsonify(structured_data)

    except Exception as e:
        print("🔥 SERVER ERROR:", e)
        return jsonify({"error": str(e)}), 500


# ==============================
# AI PROMPT BUILDER
# ==============================

def build_prompt(user_input):
    return f"""
You are a professional AI Career Consultant.

Return ONLY valid JSON in this exact structure:

{{
  "summary": "2-3 line career overview",
  "careers": [
    {{
      "name": "Career Name",
      "why": "Why suitable",
      "skills": ["skill1", "skill2", "skill3"],
      "roadmap": ["step1", "step2", "step3"],
      "future_scope": "Future opportunities"
    }},
    {{
      "name": "Career Name",
      "why": "Why suitable",
      "skills": ["skill1", "skill2"],
      "roadmap": ["step1", "step2"],
      "future_scope": "Future opportunities"
    }},
    {{
      "name": "Career Name",
      "why": "Why suitable",
      "skills": ["skill1", "skill2"],
      "roadmap": ["step1", "step2"],
      "future_scope": "Future opportunities"
    }}
  ],
  "fit_scores": {{
    "engineering": 80,
    "medical": 40,
    "government": 60,
    "business": 70
  }}
}}

Do not include markdown.
Do not include explanation.
Return only JSON.

User Input:
{user_input}
"""


# ==============================
# JSON CLEANER (VERY IMPORTANT)
# ==============================

def extract_json(text):
    """
    Cleans Gemini response and extracts valid JSON safely.
    """

    # Remove markdown code blocks
    text = re.sub(r"```json|```", "", text)

    # Extract JSON part
    json_match = re.search(r"\{.*\}", text, re.DOTALL)

    if not json_match:
        raise ValueError("No valid JSON returned by AI.")

    json_text = json_match.group()

    return json.loads(json_text)


# ==============================
# RUN APP
# ==============================

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
