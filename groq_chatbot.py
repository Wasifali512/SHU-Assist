"""
SHU Assist - Powered by Groq (100% FREE - 14,400 requests/day!)
Your AI chatbot for Salim Habib University
"""

import os
from groq import Groq
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# PASTE YOUR GROQ API KEY HERE
GROQ_API_KEY = "gsk_your_key_here"

if GROQ_API_KEY == "gsk_your_key_here":
    GROQ_API_KEY = input("Paste your Groq API key: ")

# Initialize Groq
client = Groq(api_key=GROQ_API_KEY)

print("=" * 50)
print("🤖 SHU Assist - Groq Edition (FREE)")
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

print("🎓 SHU Assist is ONLINE! (FREE - 14,400 requests/day)")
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

    print("💭 Generating answer with Groq...")
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Free, powerful model
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=500
        )
        
        print(f"\n🤖 SHU Assist: {response.choices[0].message.content}\n")
        print("-" * 50)
        
    except Exception as e:
        print(f"\n❌ Error: {e}\n")