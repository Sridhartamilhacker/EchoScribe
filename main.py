from fastapi import FastAPI, UploadFile, File, Header
from fastapi.responses import HTMLResponse
import os
import tempfile
from openai import OpenAI

app = FastAPI()

@app.get("/")
async def get_index():
    with open("index.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.post("/transcribe")
async def transcribe_audio(
    audio: UploadFile = File(...),
    authorization: str = Header(None)
):
    if not authorization or not authorization.startswith("Bearer "):
        return {"error": "API Key is missing or invalid. Please configure it in settings."}
        
    api_key = authorization.split("Bearer ")[1]
    
    # Initialize the client with the user's API key from the request
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )
    
    # Save the uploaded audio temporarily.
    extension = audio.filename.split('.')[-1] if '.' in audio.filename else 'webm'
    
    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{extension}") as temp_audio:
        temp_audio.write(await audio.read())
        temp_audio_path = temp_audio.name
        
    try:
        with open(temp_audio_path, "rb") as audio_file:
            transcription = client.audio.transcriptions.create(
                model="whisper-large-v3",
                file=audio_file
            )
        return {"text": transcription.text}
    except Exception as e:
        return {"error": str(e)}
    finally:
        if os.path.exists(temp_audio_path):
            os.remove(temp_audio_path)
