"""
SHU Assist - Flask Backend (Complete Working Version)
"""

import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

app = Flask(__name__)
CORS(app)

# Load Groq API key
GROQ_API_KEY = None
try:
    with open(".env", "r") as f:
        for line in f:
            if line.startswith("GROQ_API_KEY="):
                GROQ_API_KEY = line.split("=")[1].strip()
                break
except:
    pass

if not GROQ_API_KEY:
    print("=" * 50)
    print("⚠️ GROQ_API_KEY not found in .env file!")
    print("Please paste your Groq API key:")
    GROQ_API_KEY = input("API Key: ").strip()
    with open(".env", "w") as f:
        f.write(f"GROQ_API_KEY={GROQ_API_KEY}")

# Initialize Groq
client = Groq(api_key=GROQ_API_KEY)

# Load knowledge base
print("\n📚 Loading knowledge base...")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vector_store = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)
print("✅ Knowledge base loaded")
print("=" * 50)
print("🚀 SHU Assist Backend Running on http://localhost:5000")
print("=" * 50)

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat messages from React"""
    data = request.json
    question = data.get('question', '')
    
    if not question:
        return jsonify({'error': 'No question provided'}), 400
    
    # Search knowledge base
    results = vector_store.similarity_search(question, k=3)
    
    context = ""
    for doc in results:
        context += doc.page_content + "\n\n"
    
    # Updated prompt with greeting handling
    prompt = f"""You are SHU Assist, a friendly chatbot for Salim Habib University.

RULES:
1. If someone says "hi", "hello", "hey", "assalam-o-alaikum", or any greeting, respond with a friendly greeting and ask how you can help them about SHU.

2. ONLY answer questions about Salim Habib University. For greeting-only messages, respond warmly.

3. If the question is about SHU, ONLY use information from the context below.

4. If the question is NOT about SHU (like weather, sports, politics, etc.), say: "I can only answer questions about Salim Habib University. Please ask me about admissions, courses, fees, faculty, or policies."

5. If information is not in the context, say: "I don't have that information in my knowledge base. Please contact the university directly or check the official website."

CONTEXT:
{context}

QUESTION: {question}

ANSWER (be friendly, helpful, and concise):"""
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
            max_tokens=500
        )
        
        answer = response.choices[0].message.content
        return jsonify({'answer': answer})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    app.run(port=5000, debug=True)