
import os
import uuid
from pathlib import Path
from threading import Lock

import chromadb
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_community.document_loaders.pdf import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from langchain_groq import ChatGroq


# --------------------------------------------------
# 1. PATH CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
KNOWLEDGE_BASE_PATH = BASE_DIR.parent / "Knowledge"

VECTOR_STORE_PATH = (
    BASE_DIR
    / "Ufinn_RAG_Chatbot"
    / "VectorStore"
)

load_dotenv(BASE_DIR / ".env")


# --------------------------------------------------
# 2. MEMORY OPTIMIZATION
# --------------------------------------------------

os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

try:
    import torch
    torch.set_num_threads(1)
except Exception:
    pass


# --------------------------------------------------
# 3. EMBEDDING MANAGER
# --------------------------------------------------

class EmbeddingManager:

    def __init__(self, model_name="all-MiniLM-L6-v2"):

        self.model_name = model_name
        self.model = None
        self.lock = Lock()

    def load_model(self):

        if self.model is None:

            with self.lock:

                if self.model is None:

                    print("Loading Sentence Transformer...")

                    self.model = SentenceTransformer(
                        self.model_name,
                        device="cpu"
                    )

                    self.model.eval()

                    print("Embedding model loaded.")

        return self.model

    def generate_embedding(self, texts):

        if isinstance(texts, str):
            texts = [texts]

        model = self.load_model()

        embeddings = model.encode(
            texts,
            batch_size=8,
            show_progress_bar=False,
            convert_to_numpy=True
        )

        return embeddings


embedding_manager = EmbeddingManager()


# --------------------------------------------------
# 4. VECTOR STORE MANAGER
# --------------------------------------------------

class VectorStoreManager:

    def __init__(
        self,
        persist_directory=VECTOR_STORE_PATH,
        collection_name="pdf_documents"
    ):

        self.persist_directory = str(persist_directory)

        self.client = chromadb.PersistentClient(
            path=self.persist_directory
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={
                "description": "U Finn Salon PDF knowledge"
            }
        )

        print(
            "Existing vector count:",
            self.collection.count()
        )

    def add_documents(self, documents, embeddings):

        if len(documents) != len(embeddings):
            raise ValueError(
                "Documents and embeddings count mismatch."
            )

        # Insert in batches to limit temporary memory usage.
        batch_size = 64

        for start in range(0, len(documents), batch_size):

            end = start + batch_size

            batch_docs = documents[start:end]
            batch_embeddings = embeddings[start:end]

            ids = [
                f"doc_{uuid.uuid4()}"
                for _ in batch_docs
            ]

            self.collection.add(
                ids=ids,
                documents=[
                    doc.page_content
                    for doc in batch_docs
                ],
                metadatas=[
                    dict(doc.metadata)
                    for doc in batch_docs
                ],
                embeddings=[
                    embedding.tolist()
                    for embedding in batch_embeddings
                ]
            )

        print("Documents successfully added to ChromaDB.")

    def count(self):
        return self.collection.count()


vector_store = VectorStoreManager()


# --------------------------------------------------
# 5. LOAD PDF DOCUMENTS ONLY WHEN VECTOR IS EMPTY
# --------------------------------------------------

def load_all_pdfs():

    all_docs = []

    if not KNOWLEDGE_BASE_PATH.exists():
        raise FileNotFoundError(
            f"Knowledge folder not found: {KNOWLEDGE_BASE_PATH}"
        )

    for pdf_file in KNOWLEDGE_BASE_PATH.glob("*.pdf"):

        print("Reading PDF:", pdf_file.name)

        loader = PyPDFLoader(str(pdf_file))

        documents = loader.load()

        all_docs.extend(documents)

    print("Total PDF pages loaded:", len(all_docs))

    return all_docs


def split_docs_into_chunks(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    print("Total chunks created:", len(chunks))

    return chunks


# --------------------------------------------------
# 6. CHECK VECTOR DATABASE BEFORE DOCUMENT EMBEDDINGS
# --------------------------------------------------

def initialize_vector_database():

    existing_count = vector_store.count()

    if existing_count > 0:

        print("----------------------------------")
        print("Existing vectors found:", existing_count)
        print("Skipping PDF ingestion.")
        print("Skipping document embeddings.")
        print("Only query embeddings will be generated.")
        print("----------------------------------")

        return

    print("----------------------------------")
    print("Vector database is EMPTY.")
    print("Starting PDF ingestion...")
    print("----------------------------------")

    documents = load_all_pdfs()

    if not documents:
        raise RuntimeError(
            "No PDF documents found in Knowledge folder."
        )

    chunks = split_docs_into_chunks(documents)

    if not chunks:
        raise RuntimeError(
            "No text chunks were generated from PDFs."
        )

    print("Generating document embeddings...")

    embeddings = embedding_manager.generate_embedding(
        [doc.page_content for doc in chunks]
    )

    vector_store.add_documents(
        chunks,
        embeddings
    )

    print("PDF ingestion completed successfully.")


# IMPORTANT: Check vector count before loading PDFs or embeddings.
initialize_vector_database()


# --------------------------------------------------
# 7. RAG RETRIEVER
# --------------------------------------------------

class RAGRetriever:

    def __init__(self, vector_store, embedding_manager):

        self.vector_store = vector_store
        self.embedding_manager = embedding_manager

    def retrieve(self, query, top_k=3):

        count = self.vector_store.count()

        if count == 0:
            raise RuntimeError(
                "Vector database is empty."
            )

        # Generate embedding ONLY for the user's query.
        query_embedding = (
            self.embedding_manager.generate_embedding(
                [query]
            )[0]
        )

        results = self.vector_store.collection.query(
            query_embeddings=[
                query_embedding.tolist()
            ],
            n_results=min(top_k, count),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        retrieved_docs = []

        if results["documents"] and results["documents"][0]:

            for i, document in enumerate(
                results["documents"][0]
            ):

                retrieved_docs.append({
                    "document": document,
                    "metadata": results["metadatas"][0][i],
                    "distance": results["distances"][0][i],
                    "rank": i + 1
                })

        return retrieved_docs


rag_retriever = RAGRetriever(
    vector_store,
    embedding_manager
)


# --------------------------------------------------
# 8. GROQ LLM
# --------------------------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:

    raise ValueError(
        "GROQ_API_KEY is missing. Configure it in Render."
    )

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_tokens=700
)


# --------------------------------------------------
# 9. GENERATE FINAL ANSWER
# --------------------------------------------------

def generate_output(query, rag_retriever, llm):

    results = rag_retriever.retrieve(
        query,
        top_k=3
    )

    context = "\n\n".join(
        doc["document"]
        for doc in results
    )

    if not context:

        context = (
            "No relevant information was found "
            "in the salon knowledge database."
        )

    prompt = f"""
You are the U Finn Unisex Salon assistant.

Answer the user's question using the supplied context.

Do not invent prices, services, timings, or policies.

If the context does not contain the answer,
politely suggest contacting the salon.

Context:
{context}

Customer question:
{query}
"""

    response = llm.invoke(prompt)

    return response.content
