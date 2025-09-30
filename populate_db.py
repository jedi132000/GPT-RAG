#!/usr/bin/env python3
"""
Script to populate the vector store with sample documents
"""

import os
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings

# Load environment variables
load_dotenv()

def populate_vector_store():
    """Add sample documents to the vector store"""
    print("🚀 Populating Vector Store with Sample Documents")
    print("=" * 55)
    
    try:
        # Initialize embeddings
        embeddings = OpenAIEmbeddings()
        
        # Initialize vector store
        persist_directory = os.getenv('CHROMA_PERSIST_DIR', './chroma_db')
        vector_store = Chroma(persist_directory=persist_directory, embedding_function=embeddings)
        
        # Sample documents about various topics
        sample_docs = [
            Document(
                page_content="""
LangGraph is a library for building stateful, multi-actor applications with LLMs, used to create agent and multi-agent workflows. 
It extends LangChain Expression Language with the ability to coordinate multiple chains (or actors) across multiple steps of computation in a cyclic manner.
The main use is for adding cycles and memory to your LLM application. This is crucial for creating agent-like experiences where you need the model to call tools, reflect on the results, and potentially call more tools.
                """,
                metadata={"source": "langgraph_docs", "topic": "langgraph"}
            ),
            Document(
                page_content="""
Agentic RAG (Retrieval-Augmented Generation) refers to a sophisticated approach where AI agents can dynamically decide when and how to retrieve information from knowledge bases.
Unlike traditional RAG that always retrieves first, agentic RAG systems can:
1. Decide whether retrieval is necessary
2. Choose which knowledge sources to query
3. Iterate between retrieval and generation multiple times
4. Use tools and external APIs when needed
This makes the system more flexible and efficient for complex queries.
                """,
                metadata={"source": "rag_concepts", "topic": "agentic-rag"}
            ),
            Document(
                page_content="""
Machine Learning is a subset of artificial intelligence that enables computers to learn and make decisions from data without being explicitly programmed for every task.
Key concepts include:
- Supervised Learning: Learning from labeled examples
- Unsupervised Learning: Finding patterns in unlabeled data  
- Reinforcement Learning: Learning through trial and error with rewards
- Deep Learning: Neural networks with multiple layers
Popular applications include image recognition, natural language processing, recommendation systems, and autonomous vehicles.
                """,
                metadata={"source": "ml_basics", "topic": "machine-learning"}
            ),
            Document(
                page_content="""
Vector databases are specialized databases designed to store and query high-dimensional vectors efficiently.
They are essential for:
- Semantic search: Finding similar content based on meaning
- Recommendation systems: Suggesting similar items
- RAG systems: Retrieving relevant context for language models
- Image and audio similarity search
Popular vector databases include Chroma, Pinecone, Weaviate, and FAISS.
Vector databases use techniques like approximate nearest neighbor (ANN) search for fast similarity queries.
                """,
                metadata={"source": "vector_db_guide", "topic": "vector-databases"}
            ),
            Document(
                page_content="""
The University of Kentucky Wildcats basketball team is one of the most successful programs in college basketball history.
They play their home games at Rupp Arena in Lexington, Kentucky. The team has won 8 NCAA championships and has produced numerous NBA players.
The basketball season typically runs from November through March, with conference play in the SEC (Southeastern Conference).
Games are usually scheduled on weekends and weekday evenings, with the exact schedule released each summer before the season starts.
                """,
                metadata={"source": "uk_basketball", "topic": "sports"}
            )
        ]
        
        # Add documents to vector store
        print(f"📝 Adding {len(sample_docs)} sample documents...")
        vector_store.add_documents(sample_docs)
        
        print("✅ Successfully populated vector store!")
        print(f"📍 Location: {persist_directory}")
        
        # Test retrieval
        print("\n🔍 Testing retrieval with sample queries...")
        test_queries = [
            "What is agentic RAG?",
            "Tell me about LangGraph",
            "When do UK Wildcats play?"
        ]
        
        for query in test_queries:
            print(f"\n❓ Query: {query}")
            results = vector_store.similarity_search(query, k=1)
            if results:
                print(f"✅ Found relevant document: {results[0].metadata.get('topic', 'unknown')}")
                print(f"📄 Preview: {results[0].page_content[:100]}...")
            else:
                print("❌ No results found")
                
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Make sure your OPENAI_API_KEY is set correctly in .env file")

if __name__ == "__main__":
    populate_vector_store()