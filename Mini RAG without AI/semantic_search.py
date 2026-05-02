from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
from pinecone import Pinecone
import os

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")

pc = Pinecone(api_key=api_key)

# create connection to Pinecone
index = pc.Index("products-rag")

search_texts = ["comfortable office chair"]

# create search embeddings
model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
embeddings = model.encode(search_texts[0]).tolist()


# query Pinecone
results = index.query(vector=embeddings, top_k=1, namespace="products-rag",  include_metadata=True)


# print results
for match in results["matches"]:
    print(f"ID: {match['id']}")
    print(f"Name: {match['metadata']['name']}")
    print(f"Metadata: {match['metadata']}")
    print("\n------")