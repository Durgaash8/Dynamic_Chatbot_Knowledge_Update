# Dynamic Chatbot knowledge  Update  System

this project implements a dynamic  knowlegde expansion system for a chatbots using **sentence Transformers**. It allows the chatbot to incorporate new information  form '.txt' files into its responses, enabling it to grow smarter over time.
--- 


## Features 

- Extracts knowledge from uploaded text files.
- Converts text into vector embeddings using SentenceTransforme(`all-MiniLM-L6-v2`).
- Stores and updates a **FAISS** index for fast semantic search.
- Includes a simple **Streamlit GUI** for uploading, querying, and testing.
- Dynamically updates the chatbot's knowledge base on demand.

---
 
## Project Structure

Dynamic_Chatbot_Knowledge_Update/
│
├── app.py # Streamlit GUI interface
├── build_vector_db.py # Creates the FAISS index
├── query_engine.py # Loads index & handles queries
├── requirements.txt # Python dependencies
├── evaluation_report.md # Evaluation report
├── README.md # This file
└── vector_db/
├── knowledge_index.faiss # FAISS vector database
└── knowledge_sentences.npy # Saved sentences for retrieval
---

## How to run 

### 1. Install Dependencies 

pip install -r requirements.txt

### 2. Build Vector Database
Put your knowledge in .txt format inside a folder (e.g., knowledge_files/) and run:

''' python build_vector_db.py'''

### 3. Start Chatbot App 
''' steamlit run app.py '''

### How to Works
1. User uploads text file via Streamlit.
2. Text is broken into sentences and embedded into vectors.
3. Vectors are stored in FAISS for fast retrieval.
4. When user enters a question, the top 3 most relevant sentences are shown.

  Example Use Case 

  - Upload a .txt file containing notes or articles.
  - Ask: “What is quantum computing?”
  - The app searches stored data and returns the best matching sentences. 

  Future Upgrades
  - Automate periodic updates.
  - Add a larger language model (e.g., GPT or BERT).
  - Improve conversational interface.
  - Add logging, feedback, or memory features.

  