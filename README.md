# MEOWTON AI 🐱

MEOWTON is a personal AI assistant built using Python, FastAPI, and Google's Gemini API.

The goal of this project is to create an AI assistant with a simple interface, useful features, and a personality of its own.

## ✨ Features

- AI-powered conversations using Gemini API
- Chat interface with a clean design
- Light and dark themes
- Optional text-to-speech responses
- Chat history management
- Voice output using Edge TTS

## 🛠️ Technologies Used

- Python
- FastAPI
- HTML
- CSS
- JavaScript
- Google Gemini API
- Edge TTS

## 💻 Project Structure

```text
MEOWTON/
│
├── main.py
├── .gitignore
│
├── static/
│   ├── meowton-logo.jpeg
│   └── meowton-logo-transparent.png
│
└── templates/
    └── index.html
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/14Daksh-Fedurwar/MEOWTON-AI.git
```

### 2. Open the project folder

```bash
cd MEOWTON-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

Install the required Python packages used by the project.

```bash
pip install fastapi uvicorn jinja2 python-dotenv google-genai edge-tts playsound3 python-multipart
```

### 6. Configure the API key

Create a `.env` file in the project folder.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Never upload your actual API key to GitHub.

### 7. Run MEOWTON

```bash
python main.py
```

Open your browser and visit:

```text
http://127.0.0.1:8002
```

## 🚀 Future Improvements

- Custom AI personality
- Image generation
- Video generation
- Web search integration
- Improved memory and conversation management

## 👨‍💻 Developer

**Daksh Fedurwar**

Electrical and Computer Engineering Student

GitHub: https://github.com/14Daksh-Fedurwar

---

*MEOWTON AI — A personal AI assistant project.*

Copyright © 2026 MEOWTON.
All Rights Reserved.

Unauthorized copying, redistribution,
or commercial use of this project's
original code and assets is prohibited.
