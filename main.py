#!/usr/bin/env python3

from urllib import response

from dotenv import load_dotenv
from fastapi import FastAPI
import os
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
from google import genai
from google.genai import types

load_dotenv()


app = FastAPI()


@app.get("/")
def index():
    return FileResponse("frontend/index.html")


def read_secret():
    api_key = os.environ.get("GEMINI_API_KEY", "NOT_FOUND")
    model = os.environ.get("GEMINI_MODEL", "gemini-flash-latest")
    http_status_code = 200

    if api_key == "NOT_FOUND":
        http_status_code = 500
        raise RuntimeError("Missing GEMINI_API_KEY in environment variables")

    return api_key, model, http_status_code


class RequestData(BaseModel):
    text: str


def generate(request_text):

    api_key, model, http_status_code = read_secret()

    if http_status_code != 200:
        raise RuntimeError("Error reading environment variables")

    client = genai.Client(
        api_key=api_key,
    )

    model = model

    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text=request_text),
            ],
        ),
    ]
    generate_content_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_level="HIGH",
        ),
        system_instruction=[
            types.Part.from_text(text="""You are an expert in Malaysian Manglish.

Convert the sentence into:

1. Formal English
2. Bahasa Melayu
3. Mandarin Chinese
4. Detect slang words
5. Explain slang meaning
6. Detect tone

Return ONLY JSON:

{{
\"english\":\"\",
\"malay\":\"\",
\"mandarin\":\"\",
\"slang\":\"\",
\"explanation\":\"\",
\"tone\":\"\"
}}

Sentence:
{data.text}"""),
        ],
    )

    try:
        response = client.models.generate_content(
            model=model,
            contents=contents,
            config=generate_content_config,
        )

        raw = response.text.strip()

        if raw.startswith("```"):
            raw = raw.replace("```json", "").replace("```", "").strip()

        import json
        return json.loads(raw)

    except Exception as e:
        return {
            "english": "Error",
            "malay": "Error",
            "mandarin": "Error",
            "slang": "Error",
            "explanation": str(e),
            "tone": "Error"
        }


@app.post("/interpret")
def interpret(data: RequestData):
    result = generate(data.text)
    return JSONResponse(content=result)
