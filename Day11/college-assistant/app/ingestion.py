from pathlib import Path
import re

import numpy as np
import faiss

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from sentence_transformers import SentenceTransformer


# STEP 1: LOAD DOCUMENTS

def load_documents():

    documents = []

    data_path = Path(__file__).resolve().parent.parent / "data"

    if not data_path.exists():
        raise FileNotFoundError("Data folder not found!")

    for file_path in data_path.glob("*.txt"):

        text = file_path.read_text(encoding="utf-8")

        if text.strip():

            doc = Document(
                page_content=text,
                metadata={
                    "source": file_path.name,
                    "file_type": "txt"
                }
            )

            documents.append(doc)

    if not documents:
        raise ValueError("No text documents found!")

    print("Documents Loaded:", len(documents))

    return documents


# STEP 2: SPLIT DOCUMENTS INTO CHUNKS

def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=350,
        chunk_overlap=50,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_documents(documents)

    print("Total Chunks:", len(chunks))

    return chunks


# STEP 3: LOAD EMBEDDING MODEL

model = SentenceTransformer("all-MiniLM-L6-v2")


# STEP 4: CREATE EMBEDDINGS

def create_embeddings(chunks):

    texts = [doc.page_content for doc in chunks]

    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    )

    embeddings = np.array(embeddings).astype("float32")

    return embeddings


# STEP 5: CREATE FAISS DATABASE

def create_vector_database(embeddings):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    print("FAISS Database Created!")

    return index


# STEP 6: KEYWORD EXTRACTION

def tokenize(text):

    return set(re.findall(r"\b[a-zA-Z0-9@.+_-]+\b", text.lower()))


# STEP 7: IDENTIFY QUESTION TYPE

def get_intent_keywords(question):

    question = question.lower()

    intents = {

        "location": [
            "location", "address", "located", "situated"
        ],

        "hod": [
            "head of department", "hod", "head of the department"
        ],

        "email": [
            "email", "mail", "email id"
        ],

        "phone": [
            "phone", "contact number", "telephone", "mobile"
        ],

        "experience": [
            "experience", "years of experience"
        ],

        "achievement": [
            "achievement", "achievements", "award",
            "patent", "publication", "research"
        ],

        "courses": [
            "courses", "course", "programs", "branches"
        ],

        "placement": [
            "placement", "placements", "recruitment", "jobs"
        ]

    }

    for intent, keywords in intents.items():

        if any(keyword in question for keyword in keywords):
            return keywords

    return []


# STEP 8: HYBRID RETRIEVAL

def retrieve_documents(question, index, chunks, embeddings):

    # Convert question into embedding
    question_embedding = model.encode(
        [question],
        normalize_embeddings=True
    )

    question_embedding = np.array(
        question_embedding
    ).astype("float32")

    # FAISS semantic search
    k = min(10, len(chunks))

    distances, indices = index.search(
        question_embedding,
        k=k
    )

    # Identify question keywords
    question_words = tokenize(question)

    stopwords = {
        "what", "is", "the", "a", "an", "of",
        "in", "to", "for", "and", "who", "where",
        "when", "how", "does", "do", "are", "was",
        "were", "me", "tell", "about", "please",
        "can", "i", "my", "at", "on", "has"
    }

    question_words = question_words - stopwords

    # Identify question intent
    intent_keywords = get_intent_keywords(question)

    # Collect semantic search results
    candidates = set(indices[0].tolist())

    # Also collect keyword matching candidates
    keyword_scores = []

    for i, chunk in enumerate(chunks):

        content_words = tokenize(chunk.page_content)

        overlap = question_words.intersection(content_words)

        lexical_score = (
            len(overlap) / len(question_words)
            if question_words else 0
        )

        keyword_scores.append((i, lexical_score))

    # Add top keyword matches
    keyword_scores.sort(
        key=lambda x: x[1],
        reverse=True
    )

    for idx, score in keyword_scores[:10]:

        if score > 0:
            candidates.add(idx)

    # Calculate hybrid scores
    results = []

    for idx in candidates:

        if idx < 0 or idx >= len(chunks):
            continue

        chunk = chunks[idx]

        content = chunk.page_content.lower()

        # Semantic similarity
        semantic_score = float(
            np.dot(
                question_embedding[0],
                embeddings[idx]
            )
        )

        # Keyword similarity
        content_words = tokenize(chunk.page_content)

        overlap = question_words.intersection(content_words)

        lexical_score = (
            len(overlap) / len(question_words)
            if question_words else 0
        )

        # Intent matching
        intent_score = 0

        if intent_keywords:

            if any(
                keyword in content
                for keyword in intent_keywords
            ):
                intent_score = 1

        # Final hybrid score
        final_score = (
            0.55 * semantic_score
            + 0.25 * lexical_score
            + 0.20 * intent_score
        )

        results.append({
            "score": final_score,
            "semantic": semantic_score,
            "document": chunk
        })

    # Sort by final score
    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    # Display relevant results
    print("\nRelevant Information:")

    found = False

    for result in results[:3]:

        if result["score"] < 0.35:
            continue

        found = True

        doc = result["document"]

        print("\nSimilarity Score:",
              round(result["semantic"], 3))

        print("Hybrid Score:",
              round(result["score"], 3))

        print("Source:",
              doc.metadata["source"])

        print("Content:")
        print(doc.page_content)

    if not found:

        print("Sorry! No relevant information found.")


# STEP 9: MAIN FUNCTION

def main():

    # Load documents
    documents = load_documents()

    # Split into chunks
    chunks = split_documents(documents)

    # Generate embeddings
    embeddings = create_embeddings(chunks)

    # Create FAISS database
    index = create_vector_database(embeddings)

    print("\n================================")
    print(" COLLEGE ASSISTANT RAG READY ")
    print("================================")

    # Continuous question answering
    while True:

        question = input(
            "\nAsk your college question (exit to stop): "
        )

        if question.lower().strip() == "exit":

            print("Thank you!")
            break

        if not question.strip():

            print("Please enter a question!")
            continue

        # Retrieve relevant chunks
        retrieve_documents(
            question,
            index,
            chunks,
            embeddings
        )


if __name__ == "__main__":
    main()