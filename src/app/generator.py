from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
from langchain_core.prompts import PromptTemplate

llm=GoogleGenerativeAI(
    model='gemini-3.5-flash'
)
# here GoogleGenerativeAI(returns plain str) is imported not ChatGoogleGenerativeAI(which returns AImessage object which has .content)

prompt=PromptTemplate(
    template="""
    You are a helpful assistant.
    Answer the following question as per the given context only. Say "I don't know" if you don't know. Do not answer with made up facts out of the given context.
    context: {context}
    question: {question}
    """,
    input_variables=['context','question']
)
def generate_response(query:str, context:str)->str:
    try:
        final_prompt=prompt.invoke({'context':context,'question':query})
        res=llm.invoke(final_prompt)
        # final_res=res.content[0]['text']
        return res
    except Exception as e:
        print("error generating answer: ",e)
        return ""