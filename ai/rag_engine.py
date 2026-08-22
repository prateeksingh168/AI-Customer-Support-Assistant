from pathlib import Path
import re
from typing import List

# Setup absolute path to FAQs file
BASE_DIR = Path(__file__).resolve().parent
KNOWLEDGE_FILE = BASE_DIR / "knowledge" / "faqs.md"

knowledge_chunks: List[str] = []


def initialize_rag(knowledge_dir: str = None):
    """
    Lightweight RAG engine.
    Uses regex chunking and raw text keyword scoring.
    Requires no downloads, no ChromaDB, and no embeddings!
    """
    global knowledge_chunks

    if not KNOWLEDGE_FILE.exists():
        # Fallback in case of path changes
        alternative_path = Path("knowledge/faqs.md")
        if alternative_path.exists():
            text = alternative_path.read_text(encoding="utf-8")
        else:
            print(f"⚠️ Warning: Could not find faqs.md at {KNOWLEDGE_FILE}")
            return
    else:
        text = KNOWLEDGE_FILE.read_text(encoding="utf-8")

    # Split document by headers (## ) to get logical Q&A chunks
    chunks = re.split(r"\n(?=## )", text)
    knowledge_chunks = [chunk.strip() for chunk in chunks if chunk.strip()]
    print(f"✅ Lightweight RAG initialized with {len(knowledge_chunks)} FAQ chunks.")


def tokenize(text: str) -> set:
    """Split text into lowercase words/alphanumeric tokens."""
    return set(re.findall(r"[a-zA-Z0-9]+", text.lower()))


def search_knowledge(query: str, k: int = 2) -> List[str]:
    """
    Finds chunks that share the most common words with the query.
    """
    if not knowledge_chunks:
        initialize_rag()

    query_tokens = tokenize(query)
    scored_chunks = []

    for chunk in knowledge_chunks:
        chunk_tokens = tokenize(chunk)
        # Score is the count of matching words between query and the FAQ chunk
        score = len(query_tokens.intersection(chunk_tokens))
        scored_chunks.append((score, chunk))

    # Sort by highest match score
    scored_chunks.sort(key=lambda x: x[0], reverse=True)

    # Return top K relevant results that have at least some match (score > 0)
    return [chunk for score, chunk in scored_chunks[:k] if score > 0]


def get_rag_context(query: str) -> str:
    """Gets formatted context matching the customer's query."""
    results = search_knowledge(query)
    if not results:
        return "No relevant FAQ policies found."
    return "\n\n---\n\n".join(results)