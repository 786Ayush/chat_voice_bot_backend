# 🧠 Chat & Voice Bot Backend  

A powerful backend for a **real-time Chat and Voice Bot**, built with **FastAPI**, **WebSocket**, **Deepgram**, and **OpenAI** to provide smooth speech-to-text, text-to-speech, and AI-powered responses.  

---

## ✨ Features  
- ⚡ **FastAPI** – High-performance Python web framework.  
- 🔗 **WebSocket Support** – Real-time, continuous connection for chat and voice streaming.  
- 🗣 **Deepgram Integration** –  
  - Speech-to-text for converting user audio into text.  
  - Text-to-speech for generating voice responses.  
- 🤖 **OpenAI Integration** – Generates intelligent, context-aware responses.  
- 📡 **Scalable Architecture** – Built to handle multiple simultaneous users.  

---

## 🛠️ Tech Stack  
| Technology       | Purpose                               |  
|------------------|--------------------------------------|  
| **FastAPI**      | Backend framework for APIs and WebSocket |  
| **WebSocket**    | Real-time communication with clients  |  
| **Deepgram API** | Speech-to-text & text-to-speech       |  
| **OpenAI API**   | Response generation (LLM-based)       |  
| **Python 3.10+** | Programming language                  |  

---

## 🚀 Getting Started  

### 1️⃣ Prerequisites  
- **Python 3.10+**  
- **pip** (Python package manager)  
- Deepgram API key and OpenAI API key  

### 2️⃣ Installation  
```bash
# Clone the repository
git clone https://github.com/your-username/chat-voice-bot-backend.git

# Navigate to the project folder
cd chat-voice-bot-backend

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3️⃣ Environment Variables  
Create a `.env` file in the project root and add:  
```env
DEEPGRAM_API_KEY=your-deepgram-api-key  
OPENAI_API_KEY=your-openai-api-key  
```

---

## ▶️ Running the Server  
Start the FastAPI server with:  
```bash
uvicorn main:app --reload
```
The backend will run at [http://localhost:8000](http://localhost:8000).  

---

## 🧭 Usage  
1. Start the backend server (`uvicorn main:app --reload`).  
2. Connect your frontend WebSocket to `ws://localhost:8000/ws`.  
3. Speak into the frontend → Audio is sent to the backend →  
   - Deepgram converts it to text.  
   - OpenAI generates a response.  
   - Deepgram converts the response to speech.  
   - WebSocket streams the result back to the frontend.  

---

## 🧑‍💻 Development Notes  
- Use **async/await** with FastAPI and WebSocket for better performance.  
- Add authentication or API keys if deploying publicly.  
- Configure **CORS** to allow requests from your frontend domain.  
- Scale with a production server like **Gunicorn** or **Uvicorn workers**.  

---

## 📜 License  
This project is licensed under the **MIT License** – feel free to use and modify it.  
