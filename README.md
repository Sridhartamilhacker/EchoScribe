# EchoScribe 🎙️🤖

EchoScribe is a **Cyberpunk-themed**, lightweight, local Voice-to-Text web application. It combines a beautiful, futuristic frontend interface with a robust Python backend powered by **FastAPI** and the blazingly fast **Groq Whisper API**.

## ✨ Features
* **Cyberpunk Aesthetic:** Enjoy a slick user interface with neon colors, CRT scanlines, clipped borders, and animated glitch effects.
* **In-App API Configuration:** No need to mess with `.env` files. Securely enter your Groq API key directly from the UI settings modal (saved locally to your browser's `localStorage`).
* **Instant Transcription:** Record your voice straight from the browser. Your audio is sent to Groq and processed via `whisper-large-v3` at lightning speed.
* **Editable Results:** The transcription box is fully interactive. Read, edit, fix typos, and quickly copy the final text to your clipboard.
* **5-Minute Auto-Stop:** Automatically halts recording after 5 minutes to ensure optimal processing and avoid massive file sizes.
* **Local First:** Everything runs as a local server, ensuring minimal setup friction and quick access.

## 🚀 How to Run Locally

### 1. Prerequisites
You will need Python 3.7+ installed on your machine and a valid API key from [Groq](https://console.groq.com/keys).

### 2. Setup
Open a terminal in the project directory and create a virtual environment:

```bash
# Create virtual environment
python3 -m venv venv

# Activate it (Linux/Mac)
source venv/bin/activate
# Or on Windows: venv\Scripts\activate

# Install the required packages
pip install -r requirements.txt
```

### 3. Start the Server
Run the FastAPI application using Uvicorn:

```bash
uvicorn main:app --reload
```

### 4. Use the App
- Open your browser and navigate to `http://localhost:8000`.
- Click the **Gear Icon** (Settings) in the top right to paste your Groq API Key.
- Click the microphone to start recording your voice. 
- Click the stop icon to process your audio and get the transcription!

## 🛠️ Tech Stack
- **Frontend:** Vanilla HTML, CSS, JavaScript (No external UI frameworks needed)
- **Backend:** FastAPI, Python 3
- **AI Model:** Groq API (`whisper-large-v3`)
