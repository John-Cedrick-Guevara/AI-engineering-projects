📦 Semantic Product Search (Mini RAG with Pinecone)
🧠 Overview

This project is a lightweight Retrieval-Augmented Generation (RAG) system built using Sentence Transformers and Pinecone vector database.

It allows semantic search over a small product catalog by converting product descriptions into embeddings and retrieving the most relevant matches based on meaning rather than keywords.

🚀 Features
🔎 Semantic search using embeddings (not keyword matching)
📦 Vector storage using Pinecone
🧾 Metadata-rich retrieval (product name + description)
⚡ Fast similarity search using cosine similarity in vector space
🧱 Simple modular structure (ingestion, indexing, querying)
🏗️ Architecture
Text Query
   ↓
Sentence Transformer (Embedding Model)
   ↓
Pinecone Vector DB (Similarity Search)
   ↓
Top-K Matches
   ↓
Metadata Output (Product Info)
📁 Project Structure
.
├── create_index.py        # Creates Pinecone index
├── vectors_ingestion.py   # Embeds and uploads product data
├── semantic_search.py     # Queries vector DB and retrieves results
└── .env                   # Stores Pinecone API key
🧪 Tech Stack
Python
Sentence Transformers (all-MiniLM-L6-v2)
Pinecone Vector Database
dotenv (environment management)
⚙️ Setup Instructions
1. Clone the project
git clone https://github.com/your-username/semantic-search-rag.git
cd semantic-search-rag
2. Install dependencies
pip install sentence-transformers pinecone python-dotenv
3. Add environment variables

Create a .env file:

PINECONE_API_KEY=your_api_key_here
4. Create Pinecone index
python create_index.py
5. Insert product embeddings
python vectors_ingestion.py
6. Run semantic search
python semantic_search.py
📊 Example Output
ID: prod_001
Name: ErgoCloud Office Chair
Metadata: {
  "name": "ErgoCloud Office Chair",
  "description": "Ergonomic office chair with lumbar support..."
}
------
🧠 Key Concepts Demonstrated
Vector embeddings for semantic understanding
Approximate nearest neighbor (ANN) search
Basic RAG pipeline design
Metadata-driven retrieval
Vector database usage (Pinecone)
⚠️ Limitations (Learning Project)
No reranking layer
No caching layer
No hybrid search (keyword + vector)
No evaluation metrics
Single-model embedding approach
🚀 Future Improvements
Add hybrid search (BM25 + vector search)
Introduce reranking model for better accuracy
Build FastAPI backend for real API usage
Add caching for repeated queries
Support multiple namespaces (multi-tenant RAG)
📌 Purpose

This project was built as a foundational AI engineering exercise to understand:

How modern AI applications use embeddings + vector databases to build semantic search systems.