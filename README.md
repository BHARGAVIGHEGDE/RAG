# Patient Notes RAG Pipeline with GPT

This project demonstrates how to build a Retrieval-Augmented Generation (RAG) pipeline for healthcare patient notes using:

- SQL Server as the data source  
- LangChain for retrieval and LLM orchestration  
- ChromaDB as a vector database  
- OpenAI GPT (via LangChain) for intelligent querying  
- FastAPI to expose a REST API  

It allows you to fetch patient notes from SQL Server, embed them into a vectorstore, and then query them in natural language (for example: “Which patients have breathing issues?”).

---

## Features

- Fetch patient notes directly from SQL Server  
- Store embeddings in ChromaDB for fast semantic search  
- Use GPT to generate natural language answers  
- REST API endpoint (`/generate`) to query patient notes  
- Simple test runner with sample questions  

---

## Tech Stack

- Python 3.10+  
- FastAPI – for the API service  
- LangChain – RAG pipeline orchestration  
- Chroma – Vector database for embeddings  
- OpenAI GPT – Language model for answering queries  
- pyodbc – SQL Server connectivity  
- dotenv – Manage environment variables  

---

## Project Structure
├── app.py
├── .env
├── chroma_db/ 
├── requirements.txt 
└── README.md 


---
# Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/BHARGAVIGHEGDE/RAG.git
cd RAG
```

---

### 2. Create and Activate Virtual Environment
```bash
# Linux / Mac
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

---

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables
Create a **.env** file in the project root and add:
```bash
OPEN_API_KEY=your_api_key_here
```

---

### 5. Database Setup
Run the provided SQL script:
```bash
sqlcmd -S YourServerName -d master -i sql14.sql
```

---

### 6. Update Connection String 
In the code (inside `fetch_data()`), update the connection string:
```python
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=YourServerName;'
    'DATABASE=RAGDB;'
    'Trusted_Connection=yes;'
)
```

---

### 7. Testing
Run the script directly with a sample question:
```bash
python app.py
```

