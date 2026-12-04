Agentic Graph RAG — Startup Guide
Every time I restart my PC

1. Start Docker Desktop

Wait until Docker is running.

2. Start Ollama

Open Ollama on Windows.

Check the models:

ollama list

I should see:

qwen2.5:1.5b
nomic-embed-text:latest
gemma3:1b
3. Open PowerShell

Go to the project:

cd D:\Final_Year_Project\agentic-graph-rag
4. Start Neo4j + Redis
docker compose up -d neo4j redis

Check:

docker compose ps

Neo4j and Redis should show Up/Healthy.

5. Start the RAG application
docker compose run --rm --service-ports app

Wait for:

Uvicorn running on http://0.0.0.0:8000

Keep this terminal open.

6. Open the application

Browser:

http://localhost:8000
7. Check API health if needed

Open another PowerShell/CMD:

curl.exe http://localhost:8000/health

Expected:

{"status":"ok"}





Restart laptop
     ↓
Start Docker Desktop
     ↓
Start Ollama
     ↓
cd D:\Final_Year_Project\agentic-graph-rag
     ↓
docker compose up -d neo4j redis
     ↓
docker compose run --rm --service-ports app
     ↓
Open localhost:8000