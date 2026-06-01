from dotenv import load_dotenv
from pymongo import MongoClient
from langchain_openai import OpenAIEmbeddings,ChatOpenAI
from langchain_mongodb import MongoDBAtlasVectorSearch
import os

load_dotenv()

client = MongoClient("mongodb+srv://admin2:admin@cluster0.wgt1bpw.mongodb.net/?appName=Cluster0")

db = client["TANUJ_RAG"]
collection = db["TableofRAG"]

#embedding karava mate bcz retrive karva mate prompt enter kare enu embedding karavu pade etle 
embeddings = OpenAIEmbeddings(
    api_key=os.getenv("OPENAI_API_KEY")
)

vector_store = MongoDBAtlasVectorSearch(
    collection=collection,
    embedding=embeddings,
    index_name="rag_tanuj",
    #text_key="content"
)

query = "What is variable?"

ans = vector_store.similarity_search(query=query, k=3)

# print("Top 3 relevant ans:")
# print(ans)

context = " ".join(
    doc.page_content for doc in ans
)

prompt = f"""
Answer only based on the following context.

if answer is not found in the context, say you don't know.   

Context: {context}
Question: {query}

"""

llm = ChatOpenAI(
    model="gpt-3.5-turbo"
)

response = llm.invoke(prompt)

print(response.content)