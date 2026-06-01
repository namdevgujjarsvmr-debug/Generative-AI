from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os 
from pymongo import MongoClient


load_dotenv()
loader = PyPDFLoader("Python.pdf")
documents = loader.load()

# split karvanu model banayu
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

docs = text_splitter.split_documents(documents)  #document ne text split kare 

# embedding karvanu model type banayu chr 
embeddings = OpenAIEmbeddings(
    api_key=os.getenv("OPENAI_API_KEY")
)

#mongodb sathe connect karvanu 
client = MongoClient("mongodb+srv://admin2:admin@cluster0.wgt1bpw.mongodb.net/?appName=Cluster0")

db = client["TANUJ_RAG"]
collection = db["TableofRAG"]

for doc in docs:
    embedding = embeddings.embed_query(doc.page_content)
    document_data = {
        "text" : doc.page_content,
        "embedding" : embedding
    }
    collection.insert_one(document_data)

print("Document embedding and store successfully")