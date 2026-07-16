from app.transcriptLoader import fetchTranscript
from app.chunker import textSplitter
from app.vector_store import create_retriever, get_context
from app.generator import generate_response
from langchain_core.runnables import RunnableParallel, RunnableLambda
from langchain_core.output_parsers import StrOutputParser

# 1. Base runnables
runnable_fetchTranscript = RunnableLambda(fetchTranscript)
runnable_textSplitter = RunnableLambda(textSplitter)
runnable_create_retriever = RunnableLambda(create_retriever)

# 2. Extract video_id from the initial dictionary and process it
chain1 = (lambda x: x['video_id']) | runnable_fetchTranscript | runnable_textSplitter | runnable_create_retriever 

# 3. Create the sequence
chain_seq = RunnableParallel(
    retriever=chain1,                 # Output: {'retriever': <retriever object>, 
    query=lambda x: x['query']        #          'query': 'user question'}
) | RunnableParallel(
    # Unpack the dict and pass to get_context
    context=RunnableLambda(lambda x: get_context(query=x['query'], retriever=x['retriever'])),
    
    # Carry the query forward for the generator!
    query=lambda x: x['query']        # Output: {'context': 'transcript text...', 'query': 'user question'}
) | RunnableLambda(
    # Unpack the dict and pass to generate_response
    lambda x: generate_response(query=x['query'], context=x['context'])
) | StrOutputParser()

# 4. Run it
input_vars = {'video_id': 'AVlww2uJHAc', 'query': input("Enter your query: ")}
print("Generating response...")
print(chain_seq.invoke(input_vars))