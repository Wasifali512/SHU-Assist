"""
SHU Assist - Simplified RAG Pipeline
Reads API key directly (no dotenv issues)
"""

import os
import anthropic
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# READ API KEY DIRECTLY FROM .env FILE
api_key = None

# Method 1: Try to read .env file manually
try:
    with open(".env", "r") as f:
        for line in f:
            if line.startswith("ANTHROPIC_API_KEY="):
                api_key = line.split("=")[1].strip()
                break
except:
    pass

# Method 2: If that fails, try environment variable
if not api_key:
    api_key = os.getenv("ANTHROPIC_API_KEY")

# Method 3: If still no key, prompt user
if not api_key:
    print("=" * 50)
    print("🤖 SHU Assist - Setup")
    print("=" * 50)
    api_key = input("Paste your Anthropic API key: ").strip()
    print("\n✅ Key saved for this session\n")

print("=" * 50)
print("🤖 SHU Assist - Initializing...")
print("=" * 50)

# Load knowledge base
print("📚 Loading knowledge base...")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)
print("✅ Knowledge base loaded")

# Initialize Claude
print("🧠 Initializing Claude AI...")
claude = anthropic.Anthropic(api_key=api_key)
print("✅ Claude AI ready!")

print("\n🎓 SHU Assist is ONLINE!")
print("=" * 50)
print("\n💬 Type 'quit' to exit\n")

# Chat loop
while True:
    user_input = input("👤 You: ")
    
    if user_input.lower() == 'quit':
        print("\n👋 Goodbye!")
        break
    
    if not user_input.strip():
        continue
    
    print("🔍 Searching...")
    
    # Find relevant information
    results = vector_store.similarity_search(user_input, k=3)
    
    context = ""
    for doc in results:
        context += doc.page_content + "\n\n"
    
    # Create prompt
    prompt = f"""You are SHU Assist, a chatbot for Salim Habib University.

RULES:
1. ONLY answer questions about Salim Habib University
2. ONLY use information from the context below
3. If not about SHU, say: "I can only answer questions about Salim Habib University."
4. If info not in context, say: "I don't have that information."

CONTEXT:
{context}

QUESTION: {user_input}

ANSWER (be helpful, concise, and based ONLY on the context):"""

    print("💭 Generating answer...")
    
    try:
        response = claude.messages.create(
            model="claude-3-sonnet-20241022",
            max_tokens=500,
            temperature=0.3,
            messages=[{"role": "user", "content": prompt}]
        )
        
        print(f"\n🤖 SHU Assist: {response.content[0].text}\n")
        
    except Exception as e:
        print(f"\n❌ Error: {e}\n")