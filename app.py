from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import requests

app = FastAPI()

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:3b"

class ChatIn(BaseModel):
    message: str

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
    <body>
        <h2>Helt egen AI</h2>
        <div id="chat"></div>
        <input id="msg" />
        <button onclick="send()">Send</button>

        <script>
            async function send() {
                let msg = document.getElementById("msg").value;
                document.getElementById("chat").innerHTML += "<p><b>Du:</b> " + msg + "</p>";

                let res = await fetch("/api/chat", {
                    method: "POST",
                    headers: {"Content-Type": "application/json"},
                    body: JSON.stringify({message: msg})
                });

                let data = await res.json();
                document.getElementById("chat").innerHTML += "<p><b>AI:</b> " + data.reply + "</p>";
            }
        </script>
    </body>
    </html>
    """

@app.post("/api/chat")
def chat(inp: ChatIn):
    r = requests.post(OLLAMA_URL, json={
        "model": MODEL,
        "messages": [{"role": "user", "content": inp.message}],
        "stream": False
    })

    return {"reply": r.json()["message"]["content"]}
