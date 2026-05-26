"""
SHU Assist - Powered by Google Gemini 
Your AI chatbot for Salim Habib University
"""

import os
import google.generativeai as genai
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Load API key from .env file
api_key = None
try:
    with open(".env", "r") as f:
        for line in f:
            if line.startswith("GEMINI_API_KEY="):
                api_key = line.split("=")[1].strip()
                break
except:
    pass

if not api_key:
    print("❌ Could not find GEMINI_API_KEY in .env file")
    print("Creating .env file...")
    api_key = input("Paste your Gemini API key: ")
    with open(".env", "w") as f:
        f.write(f"GEMINI_API_KEY={api_key}")

# Configure Gemini
genai.configure(api_key=api_key)

print("=" * 50)
print("🤖 SHU Assist - Gemini Edition (FREE)")
print("=" * 50)

print("\n📚 Loading knowledge base...")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)
print("✅ Knowledge base loaded")

print("🧠 Initializing Gemini AI...")
model = genai.GenerativeModel('gemini-2.0-flash-lite')
print("✅ Gemini AI ready!")

print("\n🎓 SHU Assist is ONLINE! (100% FREE)")
print("=" * 50)
print("\n💬 Type 'quit' to exit\n")

while True:
    user_input = input("👤 You: ")
    
    if user_input.lower() == 'quit':
        print("\n👋 Goodbye!")
        break
    
    if not user_input.strip():
        continue
    
    print("🔍 Searching knowledge base...")
    
    # Search your documents
    results = vector_store.similarity_search(user_input, k=3)
    
    context = ""
    for doc in results:
        context += doc.page_content + "\n\n"
    
    prompt = f"""You are SHU Assist, a chatbot for Salim Habib University.

RULES:
1. ONLY answer questions about Salim Habib University
2. ONLY use information from the context below
3. If not about SHU, say: "I can only answer questions about Salim Habib University."
4. If info not in context, say: "I don't have that information."

CONTEXT:
{context}

QUESTION: {user_input}

ANSWER:"""

    print("💭 Generating answer with Gemini...")
    
    try:
        response = model.generate_content(prompt)
        print(f"\n🤖 SHU Assist: {response.text}\n")
        print("-" * 50)
        
    except Exception as e:
        print(f"\n❌ Error: {e}\n")