"""
SHU Assist - Data Processor with PDF Support
Handles both TXT and PDF files
"""

import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

class SHUDataProcessor:
    def __init__(self, data_dir="data", db_dir="chroma_db"):
        self.data_dir = data_dir
        self.db_dir = db_dir
        
        print("Loading AI model...")
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50,
        )
    
    def load_documents(self):
        """Load both TXT and PDF files"""
        documents = []
        
        for filename in os.listdir(self.data_dir):
            file_path = os.path.join(self.data_dir, filename)
            
            # Load Text files
            if filename.endswith('.txt'):
                print(f"Reading: {filename}")
                loader = TextLoader(file_path, encoding='utf-8')
                documents.extend(loader.load())
            
            # Load PDF files
            elif filename.endswith('.pdf'):
                print(f"Reading PDF: {filename}")
                loader = PyPDFLoader(file_path)
                documents.extend(loader.load())
        
        print(f"Loaded {len(documents)} documents")
        return documents
    
    def create_vector_store(self, documents):
        """Convert documents into a searchable database"""
        print("Splitting documents into chunks...")
        chunks = self.text_splitter.split_documents(documents)
        print(f"Created {len(chunks)} chunks")
        
        print("Creating searchable database...")
        vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=self.db_dir
        )
        
        print("Done! Database saved to 'chroma_db' folder")
        return vector_store
    
    def process_all(self):
        """Run everything"""
        print("=" * 50)
        print("SHU Assist - Data Processing (PDF Supported)")
        print("=" * 50)
        
        documents = self.load_documents()
        
        if not documents:
            print("ERROR: No documents found in 'data' folder!")
            return None
        
        vector_store = self.create_vector_store(documents)
        print("\n✅ Data processing complete!")
        return vector_store

if __name__ == "__main__":
    processor = SHUDataProcessor()
    processor.process_all()