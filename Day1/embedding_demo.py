from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model="all-MiniLM-L6-v2")

docs = [
    "What is machine learning?",
    "How does neural network work?",
    "Explain deep learning concepts.",
]

doc_embeddings = embeddings.embed_documents(docs)
query = embeddings.embed_query("What is AI?")

print(f"Document embeddings shape: {len(doc_embeddings)} docs, {len(doc_embeddings[0])} dimensions")
print(f"Query embedding shape: {len(query)} dimensions")

from numpy import dot
from numpy.linalg import norm

for i, doc in enumerate(docs):
    similarity = dot(query, doc_embeddings[i]) / (norm(query) * norm(doc_embeddings[i]))
    print(f"Similarity with '{doc}': {similarity:.4f}")
