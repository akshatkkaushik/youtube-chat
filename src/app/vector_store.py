from dotenv import load_dotenv
load_dotenv()
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from langchain_core.vectorstores import VectorStoreRetriever
embedding_model=HuggingFaceEndpointEmbeddings(
    model='sentence-transformers/all-MiniLM-L6-v2'
)
def create_retriever(chunks:list)->VectorStoreRetriever|None:
    try:
        vector_store=FAISS.from_texts(
        texts=chunks,
        embedding=embedding_model
        )
        retriever=vector_store.as_retriever(
            search_type='similarity',
            search_kwargs={'k':3}
        )
        return retriever
    except Exception as e:
        print('error creating vector store:',e)
        return None

def get_context(query:str,retriever:VectorStoreRetriever)->str: #query->context
    try:
        # retriever=create_retriever()
        retrieved_docs=retriever.invoke(query)
        context="\n\n".join([ret_doc.page_content for ret_doc in retrieved_docs])
        return context
    except Exception as e:
        print("error getting context",e)
        return ""
