from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# College knowledge base
documents = [
    """
    Document ID: EXAM-NOTICE-014
    Title: Semester Examination Form Notice
    Status: Active
    The last date to submit the semester examination
    form is 15 January 2027.
    A late fee applies after this date.
    """
]

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Convert documents into embeddings
embeddings = model.encode(documents)

# Create FAISS search index
embeddings = np.array(embeddings).astype("float32")
index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

# Student question
question = input("Ask your question: ")

# Convert question into embedding
question_embedding = model.encode([question])
question_embedding = np.array(question_embedding).astype("float32")

# Search knowledge base
distances, indices = index.search(question_embedding, k=1)

# Retrieve document
retrieved_document = documents[indices[0][0]]

print("\nRetrieved Document:")
print(retrieved_document)

print("\nFinal Answer:")
print("The last date to submit the semester examination form is 15 January 2027. A late fee applies after this date.")
print("Source: EXAM-NOTICE-014")