import os
import chromadb
import uuid
from langchain_core.documents import Document
from langchain_community.document_loaders.pdf import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from langchain_groq import ChatGroq
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_BASE_PATH = BASE_DIR / "Knowledge"

def load_all_pdfs():
    num_docs = 0
    all_docs = []

    for filename in os.listdir(str(KNOWLEDGE_BASE_PATH)):
        if filename.lower().endswith(".pdf"):
            pdf_path = os.path.join(KNOWLEDGE_BASE_PATH, filename)
            loader = PyPDFLoader(pdf_path)
            doc = loader.load()
            all_docs.extend(doc)
            num_docs += 1

    print("Number of documents loaded:", num_docs)
    return all_docs

all_documents = load_all_pdfs()

#Converting documents into Chunks

def split_docs_into_chunks(documents, chunk_size=500, chunk_overlap=50):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = chunk_size,
        chunk_overlap = chunk_overlap
    )

    chunked_docs = text_splitter.split_documents(documents)

    print("Number of chunks created:", len(chunked_docs))
    return chunked_docs

chunked_documents = split_docs_into_chunks(all_documents)


# Creating Embeddings for all the chunks

class EmbeddingManager:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model_name = model_name
        print("Loading Model ... " , self.model_name)
        self.model = SentenceTransformer(self.model_name)
        print("embedding dimensions: ", self.model.get_sentence_embedding_dimension())

    def generate_embedding(self, text):
        embeddings = self.model.encode(text, show_progress_bar=True)
        print("embeddings shape: ", embeddings.shape)
        return embeddings

embedding_manager = EmbeddingManager()

class VectorStoreManager:
    def __init__(self,persist_directory=None,collection_name="pdf_documents"):
        self.collection_name = collection_name

        if persist_directory is None:
            persist_directory = (
                Path(__file__).resolve().parent
                / "Ufinn_RAG_Chatbot"
                / "VectorStore"
            )

        self.persist_directory = str(persist_directory)
        self.collection = None
        self.client = None

        self._initialize_store()

    def _initialize_store(self):
        os.makedirs(self.persist_directory, exist_ok=True)

        #create a client
        self.client = chromadb.PersistentClient(path = self.persist_directory)

        #create a collection
        self.collection = self.client.get_or_create_collection(
            name = self.collection_name,
            metadata = {"description": "vector stores collections for pdf embeddings in RAG "}
        )

        print("Initialized the vector store with collection: ", self.collection_name)
        print("docs in collection:", self.collection.count())

    def add_documents(self, documents, embeddings):
        if len(documents) != len(embeddings):
            raise ValueError("The number of documents and embeddings must be the same.")

        #store -> id, embeddings, document, metadata
        ids = []
        all_metadata = []
        documents_content = []
        embeddings_list = []

        for i, (doc, embedding) in enumerate(zip(documents, embeddings)):
            doc_id = f"doc_{uuid.uuid4()}"
            ids.append(doc_id)

            metadata = dict(doc.metadata)
            metadata["doc_index"] = i
            metadata["content_length"] = len(doc.page_content)
            all_metadata.append(metadata)

            documents_content.append(doc.page_content)

            embeddings_list.append(embedding.tolist())

            self.collection.add(
                ids = ids,
                metadatas = all_metadata,
                documents = documents_content,
                embeddings = embeddings_list
            )
vector_store = VectorStoreManager()

# Ingest PDFs only if the vector store is empty.
if vector_store.collection.count() == 0:

    if chunked_documents:
        texts = [
            doc.page_content
            for doc in chunked_documents
        ]

        embeddings = embedding_manager.generate_embedding(texts)

        vector_store.add_documents(
            chunked_documents,
            embeddings
        )

        print("PDF ingestion completed successfully.")

else:
    print("Existing PDF embeddings found. Skipping ingestion.")


class RAGRetriever:
    def __init__(self, vector_store, embedding_manager):
        self.embedding_manager = embedding_manager
        self.vector_store = vector_store

    def retrieve(self, query, top_k=5, score_threshold=0.0):
        #query -> embeddings
        query_embeddings = self.embedding_manager.generate_embedding([query])[0]

        count = self.vector_store.collection.count()

        if count == 0:
            return []

        results = self.vector_store.collection.query(
            query_embeddings=[query_embeddings.tolist()],
            n_results=min(top_k, count)
        )

        retrieved_docs = []

        if results["documents"] and results["documents"][0]:
            ids = results["ids"][0]
            metadatas = results["metadatas"][0]
            documents = results["documents"][0]
            distances = results["distances"][0]

            for i ,(doc_id, metadata, document, distance) in enumerate(zip(ids, metadatas, documents, distances)):
                similarity_score = 1 - distance

                if similarity_score >= score_threshold:
                    retrieved_docs.append({
                        "id": doc_id,
                        "metadata": metadata,
                        "document": document,
                        "distance": distance,
                        "similarity_score": similarity_score,
                        "rank": i + 1
                    })
        return retrieved_docs

rag_retriever = RAGRetriever(vector_store, embedding_manager)
# rag_retriever.retrieve("Where is the exact location of this salon")

#Integrating with llms

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from backend/.env")

llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_tokens=1024
)

#Generate output using Retrieval

def generate_output(query, rag_retriever, llm, top_k=3):
    results = rag_retriever.retrieve(query, top_k=top_k)

    context = "\n".join([doc["document"] for doc in results]) if results else ""

    if not context:
        print("No relevant documents found for the query.")

    prompt = f""" Use given context to generate the answer for the query.
    Context: {context}
    Query: {query}
    """

    answer = llm.invoke(prompt)
    return answer.content


# answer = generate_output("Where is the exact location of this salon", rag_retriever, llm)


