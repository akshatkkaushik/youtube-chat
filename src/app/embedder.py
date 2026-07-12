import os
from dotenv import load_dotenv
load_dotenv()
from langchain_huggingface import HuggingFaceEndpointEmbeddings
# from chunker import textSplitter
embedding_model=HuggingFaceEndpointEmbeddings(
    model="sentence-transformers/all-MiniLM-L6-v2"
)
def embed_documents(chunks:list)->list:
    try:
        embedded_chunks=embedding_model.embed_documents(chunks)
        return embedded_chunks
    except Exception as e:
        print("error embedding the documents",e)
        return []
