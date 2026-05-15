import os
import getpass
from groq import Groq
from dotenv import load_dotenv
from rag.retriever import retrieve, build_context

SYSTEM_PROMPT = """You are a helpful HR assistant.
Answer the user's question using ONLY the context provided below.
If the context does not contain enough information, say so — do not make things up.
Always cite the section name when referencing specific information."""

load_dotenv()  # Load environment variables from .env file

if "GROQ_API_KEY" not in os.environ:
    os.environ["GROQ_API_KEY"] = getpass.getpass("Enter your Groq API key: ")

groq_client = Groq()   # Reads GROQ_API_KEY from environment automatically
GROQ_MODEL  = "openai/gpt-oss-safeguard-20b"

def rag(query: str, top_k: int = 5):
    """
    End-to-end RAG pipeline:
      1. Retrieve relevant chunks from Qdrant
      2. Format them as a context block
      3. Send context + query to Groq and return the answer
    """
    # Step 1 — Retrieve
    chunks = retrieve(query, top_k=top_k)
    if not chunks:
        return "No relevant content found in the document.", ""

    # Step 2 — Build context
    context = build_context(chunks)

    # Step 3 — Generate
    user_message = f"Context:\n{context}\n\nQuestion: {query}"

    response = groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user",   "content": user_message},
        ],
        temperature=0.2,   # Low = factual;  High = creative
    )
    return response.choices[0].message.content, context


def main() -> None:
    print("RAG HR Policies CLI")
    print("Ask a question, or type 'q', 'quit', or 'exit' to stop.")

    while True:
        try:
            query = input("\nYour question: ").strip()
        except KeyboardInterrupt:
            print("\nInterrupted. Goodbye!")
            break
        except EOFError:
            print("\nEnd of input. Goodbye!")
            break

        if not query:
            print("Please enter a question.")
            continue

        if query.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break

        try:
            answer, context = rag(query)
            print(answer)
            print(f"{250*'='}")
            print(f"\n\nSOURCES:\n {context}")
        except Exception as exc:
            print(f"Request failed: {exc}")


if __name__ == "__main__":
    main()