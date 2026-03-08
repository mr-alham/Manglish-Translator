import json

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from dotenv import load_dotenv

import google.generativeai as genai


# Load environment variables
load_dotenv()

API_KEY = os.getenv("AIzaSyDN73alqPpVHvgxoyrG_V7lbI8_MMNI1xw")
if not API_KEY:
    raise RuntimeError("Missing GEMINI_API_KEY in .env")


# Configure Gemini
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-flash-latest")


# Create FastAPI app
app = FastAPI()


# Request body structure
class ManglishRequest(BaseModel):
    text: str


# Serve the frontend page
@app.get("/")
def homepage():
    return FileResponse("frontend/index.html")


# AI interpretation API
@app.post("/interpret")
def interpret(data: ManglishRequest):

    prompt = f"""
You are an expert in Malaysian Manglish.

Convert the sentence into:

1. Formal English
2. Bahasa Melayu
3. Mandarin Chinese
4. Detect slang words
5. Explain slang meaning
6. Detect tone

Return ONLY JSON:

{{
"english":"",
"malay":"",
"mandarin":"",
"slang":"",
"explanation":"",
"tone":""
}}

Sentence:
{data.text}
"""

    try:

        response = model.generate_content(prompt)

        output = response.text.strip()

        # Remove markdown formatting if Gemini adds it
        if output.startswith("```"):
            output = output.replace("```json", "").replace("```", "").strip()

        return json.loads(output)

    except Exception as e:

        return {
            "english": "Error generating response",
            "malay": "",
            "mandarin": "",
            "slang": "",
            "explanation": str(e),
            "tone": "unknown"
        }
