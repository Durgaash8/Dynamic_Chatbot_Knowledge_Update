import streamlit as st
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load FAISS index
index = faiss.read_index("vector_db/knowledge_index.faiss")

# Load knowledge sentences
knowledge_sentences = np.load("vector_db/knowledge_sentences.npy", allow_pickle=True)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Streamlit App UI
st.title("Dynamic Chatbot - FAISS Powered")
st.markdown("Ask me anything based on my knowledge base!")

user_query = st.text_input("Your Question:")

if user_query:
    # Embed the user query
    query_vector = model.encode([user_query]).astype("float32")

    # Search FAISS index for similar sentence
    top_k = 3
    distances, indices = index.search(query_vector, top_k)

    st.subheader("Top Answers:")
    for i, idx in enumerate(indices[0]):
        st.write(f"{i+1}. {knowledge_sentences[idx]}")
