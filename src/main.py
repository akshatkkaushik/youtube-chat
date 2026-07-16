from app.transcriptLoader import fetchTranscript
from app.chunker import textSplitter
# from app.embedder import embed_documents
from app.vector_store import create_retriever, get_context
from app.generator import generate_response

video_id="jmy0LaGET1I" #jmy0LaGET1I
# AVlww2uJHAc
transcript=fetchTranscript(video_id)
chunks=textSplitter(transcript)
retriever=create_retriever(chunks)
query=input("Enter your query: ")
context=get_context(query,retriever)
final_res=generate_response(query, context)
print(final_res)


# embedded_chunks=embed_documents(chunks)
# print("transcripts: ",transcript)
# print("len chunks: ",len(chunks))
# print("chunks: ",chunks)
# print("len embedded_chunks: ",len(embedded_chunks))
# print("embedded chunks: ",embedded_chunks)