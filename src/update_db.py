import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

def update_vector_db():
    data_path = "data/"
    db_path = "vector_db/"
    
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vector_db = Chroma(persist_directory=db_path, embedding_function=embeddings)
    
    print("Analyse du dossier data/...")
    new_docs = []
    
    for file in os.listdir(data_path):
        if file.endswith(".pdf"):
            print(f"Traitement de : {file}")
            loader = PyPDFLoader(os.path.join(data_path, file))
            pages = loader.load()
            
            text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=100)
            chunks = text_splitter.split_documents(pages)
            new_docs.extend(chunks)

    if new_docs:
        vector_db.add_documents(new_docs)
        print(f"Succès : {len(new_docs)} fragments ajoutés.")
    else:
        print("Aucun nouveau document trouvé.")

if __name__ == "__main__":
    update_vector_db()