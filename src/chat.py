import logging
import os
from storage.vector_store import VectorStore
from processors.summarizer import Summarizer
from dotenv import load_dotenv

# Load config
load_dotenv("config/secrets.env")

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def chat_loop():
    print("Initializing Chat Interface...")
    vector_store = VectorStore()
    summarizer = Summarizer()
    
    print("Chat Interface Ready. Type 'exit' to quit.")
    
    while True:
        query = input("\nYou: ")
        if query.lower() in ['exit', 'quit']:
            break
            
        # 1. Retrieve relevant docs
        results = vector_store.query(query, n_results=3)
        
        if not results or not results['documents'][0]:
            print("Bot: No relevant information found.")
            continue
            
        context = "\n\n".join(results['documents'][0])
        
        # 2. Generate answer using LLM
        # We'll use the summarizer's LLM client for this ad-hoc query
        prompt = f"""
        Answer the user's question based on the following context.
        If the answer is not in the context, say "I don't have that information."
        
        Context:
        {context}
        
        Question:
        {query}
        """
        
        if summarizer.openai_client:
            response = summarizer.openai_client.chat.completions.create(
                model=summarizer.model,
                messages=[{"role": "user", "content": prompt}]
            )
            answer = response.choices[0].message.content
        elif summarizer.gemini_model:
            response = summarizer.gemini_model.generate_content(prompt)
            answer = response.text
        else:
            answer = f"[MOCK ANSWER based on context]\n{context[:200]}..."
            
        print(f"Bot: {answer}")

if __name__ == "__main__":
    chat_loop()
