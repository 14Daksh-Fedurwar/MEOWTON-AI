from fastapi import FastAPI, Request, HTTPException, UploadFile, File, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import uvicorn
from google import genai
from google.genai import types
from dotenv import load_dotenv
from pathlib import Path
import os
import asyncio
import edge_tts
from playsound3 import playsound

async def generate_voice(text):
    voice = edge_tts.Communicate(
        text,
        voice="en-US-AriaNeural",
        pitch="+0Hz",
        rate="+10%"
    )
    await voice.save("meowton_voice.mp3")

def speak(text):
    asyncio.run(generate_voice(text))
    playsound("meowton_voice.mp3")

# Load Gemini API key
load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found!")
    exit()

client = genai.Client(api_key=api_key)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

class ChatRequest(BaseModel):
    message: str
    voice: bool = True

print("==============================")
print("          MEOWTON")
print("==============================")
print("Your AI assistant is ready!")
print("Type 'exit' to stop.")
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config={
        "system_instruction": """
        Your name is MEOWTON.
        You are a personal AI assistant.
        You were created by your developer.
        Always identify yourself as MEOWTON when asked your name.
        Be friendly, helpful and intelligent.
        """
    }
)
from fastapi import BackgroundTasks

@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )

MAX_UPLOAD_BYTES = 15 * 1024 * 1024  # 15 MB total

@app.post("/chat")
def chat_endpoint(
    background_tasks: BackgroundTasks,
    message: str = Form(""),
    voice: bool = Form(True),
    files: list[UploadFile] = File(default=[])
):
    try:
        message = message.strip()

        if not message and not files:
            raise HTTPException(
                status_code=400,
                detail="Please enter a message or attach a file."
            )

        if not message:
            message = "Please examine the attached file(s)."

        parts = [
            types.Part.from_text(text=message)
        ]

        total_bytes = 0

        for uploaded_file in files:
            if not uploaded_file.filename:
                continue

            mime_type = uploaded_file.content_type or ""

            if not (
                mime_type.startswith("image/")
                or mime_type == "application/pdf"
            ):
                raise HTTPException(
                    status_code=415,
                    detail="Only images and PDF files are supported."
                )

            remaining = MAX_UPLOAD_BYTES - total_bytes
            file_bytes = uploaded_file.file.read(remaining + 1)

            if len(file_bytes) > remaining:
                raise HTTPException(
                    status_code=413,
                    detail="Total attachment size must be below 15 MB."
                )

            if not file_bytes:
                raise HTTPException(
                    status_code=400,
                    detail=f"{uploaded_file.filename} is empty."
                )

            total_bytes += len(file_bytes)

            parts.append(
                types.Part.from_bytes(
                    data=file_bytes,
                    mime_type=mime_type
                )
            )

        response = chat.send_message(parts)
        reply = response.text

        if voice:
            background_tasks.add_task(speak, reply)

        return {"reply": reply}

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8002)