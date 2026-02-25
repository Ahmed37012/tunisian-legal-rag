import os
import sys
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

load_dotenv()

def get_rag_response(question):
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    if not os.path.exists("vector_db"):
        return "Erreur : Base vector_db introuvable."
        
    vector_db = Chroma(
        persist_directory="vector_db",
        embedding_function=embeddings
    )
    
    docs = vector_db.similarity_search(question, k=5)
    contexte = "\n\n".join([d.page_content for d in docs])
    
    llm = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.3-70b-versatile",
        temperature=0
    )
    
    prompt = f"""Cite toujours l'article de loi si tu le trouves dans le contexte

    CONTEXTE :
    {contexte}

    QUESTION : 
    {question}

    RÉPONSE :"""
    
    response = llm.invoke(prompt)
    return response.content

if __name__ == "__main__":
    test_query = "Quelles sont les conditions de la période d'essai ?"
    print("-" * 30)
    print(get_rag_response(test_query))
    print("-" * 30)