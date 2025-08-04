# Evaluation Report - Dynamic Knowledge Update Chatbot

## Objective
To implement a system that dynamically expands a chatbot’s knowledge base by periodically updating the FAISS vector database with new information.

---

## System Features
-  Extracts and cleans new knowledge from text files.
- Generates sentence embeddings using `SentenceTransformer`.
- Creates and saves a FAISS index for similarity search.
- Provides a Streamlit-based GUI for user interaction.
- Displays top 3 most relevant answers to any query.

---

## Test Scenarios

### Test Case 1:
**Query:** "What is artificial intelligence?"  
**Output:** Returns relevant sentence(s) from knowledge base discussing AI.

### Test Case 2:
**Query:** "Tell me something about deep learning."  
**Output:** Shows content related to deep learning concepts.

### Test Case 3:
**Query:** "Who created Python programming?"  
**Output:** Correctly finds sentence about Python's creator.

---

## Performance & Accuracy
- **Response Time:** Less than 1 second per query.
- **Accuracy:** High relevance when tested with real-world queries from knowledge files.
- **Error Handling:** System avoids crashing when user input is empty or out-of-scope.

---

## Limitations
- Only as good as the uploaded `.txt` content.
- Doesn’t use advanced contextual memory or deep reasoning.
- GUI is simple; could be enhanced with better UI/UX.

---

## Future Improvements
- Add scheduler for automated knowledge updates.
- Use larger models like BERT or GPT embeddings.
- Add question-answering layer on top of FAISS.

---

## Conclusion
The chatbot successfully integrates dynamic knowledge from new sources using FAISS and Sentence Transformers, enabling it to expand its intelligence over time.

