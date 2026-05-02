from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec
import os

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")

pc = Pinecone(api_key=api_key)

# create connection to Pinecone
pc.create_index(
    name="products-rag",
    dimension=384,
    spec=ServerlessSpec(
        cloud='aws',
        region='us-east-1'
    )
)

