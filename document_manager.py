#!/usr/bin/env python3
"""
Document Management for GPT-RAG Application
Allows users to upload and manage documents in the knowledge base
"""

import os
from typing import List
from langchain.document_loaders import TextLoader, PyPDFLoader, CSVLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from app import vector_store, embeddings

class DocumentManager:
    def __init__(self):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
    
    def load_document(self, file_path: str, file_type: str = "txt") -> List[Document]:
        """Load a document based on its type"""
        try:
            if file_type.lower() == "pdf":
                loader = PyPDFLoader(file_path)
            elif file_type.lower() == "csv":
                loader = CSVLoader(file_path)
            else:  # Default to text
                loader = TextLoader(file_path)
            
            documents = loader.load()
            return self.text_splitter.split_documents(documents)
        
        except Exception as e:
            print(f"Error loading document {file_path}: {e}")
            return []
    
    def add_document_to_vectorstore(self, documents: List[Document]) -> bool:
        """Add documents to the vector store"""
        if not vector_store or not documents:
            return False
        
        try:
            vector_store.add_documents(documents)
            print(f"✅ Added {len(documents)} document chunks to vector store")
            return True
        except Exception as e:
            print(f"❌ Error adding documents to vector store: {e}")
            return False
    
    def process_uploaded_file(self, file_path: str, file_name: str) -> tuple[bool, str]:
        """Process an uploaded file and add it to the knowledge base"""
        file_extension = os.path.splitext(file_name)[1][1:].lower()
        
        # Load and split the document
        documents = self.load_document(file_path, file_extension)
        
        if not documents:
            return False, f"Failed to load document: {file_name}"
        
        # Add to vector store
        success = self.add_document_to_vectorstore(documents)
        
        if success:
            return True, f"Successfully added {len(documents)} chunks from {file_name}"
        else:
            return False, f"Failed to add {file_name} to knowledge base"
    
    def get_document_count(self) -> int:
        """Get the approximate number of documents in the vector store"""
        try:
            # This is a rough estimate - ChromaDB doesn't have a direct count method
            test_results = vector_store.similarity_search("test", k=1000)
            return len(test_results) if test_results else 0
        except:
            return 0

# Global document manager instance
doc_manager = DocumentManager()