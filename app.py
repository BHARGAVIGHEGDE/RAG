import os
import pyodbc
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel

from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA

load_dotenv()


app = FastAPI()


def fetch_data():
    """Fetch patient notes from SQL Server."""
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=Pradeep;'
        'DATABASE=RAGDB;'
        'Trusted_Connection=yes;'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT PatientID, Notes FROM PatientNotes")
    rows = cursor.fetchall()
    conn.close()


    unique_docs = list({(row[0], row[1]) for row in rows})
    texts = [f"PatientID: {pid}, Notes: {note}" for pid, note in unique_docs]
    return texts


def build_vectorstore(docs):
    embeddings = OpenAIEmbeddings()
    vectordb = Chroma.from_texts(
        texts=docs,
        embedding=embeddings,
        persist_directory="./chroma_db"
    )
    vectordb.persist()
    return vectordb


def build_qa(vectordb):
    llm = ChatOpenAI(model="gpt-4", temperature=0)
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectordb.as_retriever()
    )
    return qa


print("Fetching data from SQL Server...")
docs = fetch_data()

print("Building vectorstore...")
vectordb = build_vectorstore(docs)

print("Setting up RAG pipeline with GPT...")
qa = build_qa(vectordb)


class QueryRequest(BaseModel):
    question: str

@app.post("/generate")
def generate_text(req: QueryRequest):
    answer = qa.run(req.question)
    return {"question": req.question, "answer": answer}

if __name__ == "__main__":
    # Dummy inputs for testing
    test_questions = [
        "Which patients have breathing issues?",
        "Summarize all patient health problems.",
        "Who has diabetes?"
    ]

    for q in test_questions:
        print(f"\nQ: {q}")
        answer = qa.run(q)
        print("A:", answer)
