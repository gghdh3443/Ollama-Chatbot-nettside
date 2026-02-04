# Ollama AI Chat – Kjør AI lokalt på din PC

Dette er en enkel nettside hvor du kan chatte med en AI som kjører lokalt på maskinen din.

# 1. Last ned riktige Ollama-modell

Ollama pull llama3.2:3b

# 2. Last ned prosjektet

Kopier repo til PCen-din.

# 3. Lag et virtuelt miljø

python -m venv .venv

# 4. Aktiver miljøet

.venv\Scripts\activate

# Installer de nødvendige filene

pip install -r requirements.txt



# start nettsiden

python -m uvicorn app:app --reload

Åpne i nettleser:

http://127.0.0.1:8000

Nå har du din egen AI-chat.

