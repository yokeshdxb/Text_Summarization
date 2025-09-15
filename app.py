from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI()

# Set your Gemini API key
GEMINI_API_KEY = ""
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"

class SummarizationRequest(BaseModel):
    text: str
    max_tokens: int = 150 # Limit for summary

@app.post("/Summarize")
def summarize_text(request: SummarizationRequest):
    headers = {"Content-Type": "application/json"}
    params = {"key": GEMINI_API_KEY}

    # Prompt to instruct Summarize
    prompt = (
        f"Summarize the following text:\n\n"
        f"{request.text}"
    )

    #payload = {
       # "contents": [{"parts": [{"text": prompt}]}],
       #"generationConfig": [{"maxOutputTokens": request.max_tokens}]
    #}

    payload = {
    "contents": [
        {
            "parts": [{"text": prompt}]
        }
    ]
    }

     # Add generationConfig *outside* contents
    params = {
    "key": GEMINI_API_KEY,
    "alt": "json"
     }

     # Send generationConfig in the *POST request body*, not nested in 'contents'
    payload["generationConfig"] = {
    "maxOutputTokens": request.max_tokens
     }

    response = requests.post(GEMINI_API_URL, headers=headers, params=params, json=payload)

    if response.status_code != 200:
        return {"error": response.text}

    data = response.json()
    summary_text = (
        data.get("candidates", [{}])[0]
        .get("content", {})
        .get("parts", [{}])[0]
        .get("text", "")
    )

    return {"summary": summary_text}
