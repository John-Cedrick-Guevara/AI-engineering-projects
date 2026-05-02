from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
from pinecone import Pinecone
import os

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")

# create connection to Pinecone
pc = Pinecone(api_key=api_key)
index = pc.Index("products-rag")

# embeddings function
def create_embeddings(texts):
  model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
  return model.encode(texts).tolist()


products= [
  {
    "id": "prod_001",
    "name": "ErgoCloud Office Chair",
    "description": "Ergonomic office chair with lumbar support, adjustable height, breathable mesh back, and 360-degree swivel wheels designed for long working hours."
  },
  {
    "id": "prod_002",
    "name": "VoltEdge Mechanical Keyboard",
    "description": "Compact 75% mechanical keyboard with RGB lighting, hot-swappable switches, and aluminum frame for gaming and productivity."
  },
  {
    "id": "prod_003",
    "name": "HydraBoost Smart Water Bottle",
    "description": "Smart water bottle that tracks hydration, syncs with mobile app, and reminds users to drink water throughout the day."
  },
  {
    "id": "prod_004",
    "name": "AuraSleep Memory Foam Pillow",
    "description": "Memory foam pillow with cooling gel layer designed to support neck alignment and improve sleep quality."
  },
  {
    "id": "prod_005",
    "name": "NanoClean Air Purifier",
    "description": "HEPA air purifier that removes 99.97% of dust, allergens, and pollutants with smart air quality sensors and auto mode."
  },
  {
    "id": "prod_006",
    "name": "FocusBeam LED Desk Lamp",
    "description": "Adjustable LED desk lamp with brightness control, multiple color temperatures, and eye-care anti-glare technology."
  },
  {
    "id": "prod_007",
    "name": "StrideX Running Shoes",
    "description": "Lightweight running shoes with shock absorption, breathable mesh upper, and high-traction rubber outsole for all terrains."
  },
  {
    "id": "prod_008",
    "name": "PocketPro Portable SSD 1TB",
    "description": "High-speed portable SSD with USB-C connectivity, 1TB storage capacity, and durable shock-resistant metal casing."
  },
  {
    "id": "prod_009",
    "name": "SmartCook Mini Air Fryer",
    "description": "Compact air fryer with digital controls, preset cooking modes, and rapid air circulation for healthier frying."
  },
  {
    "id": "prod_010",
    "name": "VisionX 4K Webcam",
    "description": "4K ultra HD webcam with autofocus, low-light correction, and built-in noise-reduction microphone for video calls and streaming."
  }
]

embeddings = [create_embeddings(product["description"]) for product in products]
metadatas = [product for product in products]
ids = [product["id"] for product in products]

# upsert to Pinecone
index.upsert(vectors=zip(ids, embeddings, metadatas), namespace="products-rag")



