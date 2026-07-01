"""
Run this once (and again any time a PDF changes) to (re)build ChromaDB.
Usage: python -m app.ingest.ingest_docs
"""

import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from app.config import settings


Docs ={
    "community_rules": "data/community_rules.pdf",
    "pet_policy": "data/pet_policy.pdf",
    "amenities_info": "data/amenities_info.pdf",
    "leasing_faq": "data/leasing_faq.pdf",
    "maintenance_policy": "data/maintenance_policy.pdf"
}

def ingest():
    embeddings = OpenAIEmbeddings(model=settings.EMBEDDING_MODEL,api_key=settings.OPENAI_API_KEY)
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

    for collection_name, pdf_path in Docs.items():
        if not os.path.exists(pdf_path):
            print(f"PDF file '{pdf_path}' does not exist. Skipping.")
            continue
        print(f"Processing '{pdf_path}'...")
        loader = PyPDFLoader(pdf_path)
        pages = loader.load()

        chunks = splitter.split_documents(pages)
        print(f"Split into {len(chunks)} chunks.")

        for chunk in chunks:
            chunk.metadata["source"] = pdf_path

        Chroma.from_documents(chunks, embeddings, collection_name=collection_name, persist_directory=settings.CHROMA_DIR)
        print(f"Collection '{collection_name}' created and persisted in '{settings.CHROMA_DIR}'.")

if __name__ == "__main__":
    ingest()

