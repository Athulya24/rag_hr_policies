import requests


GITHUB_RAW_URL = "https://raw.githubusercontent.com/tnahddisttud/sample-doc/refs/heads/main/atliqai_hr_policies.txt"
CHUNK_SIZE = 50

# Loading the Document
def load_document(url: str) -> str:
    """Fetch a plain-text file from a raw GitHub URL."""
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    raw_text = response.text
    # print(f"Loaded {len(raw_text):,} characters")
    # print(raw_text[:400])  # Sanity check  
    return raw_text

def parse_word_chunks(text: str, chunk_size: int = CHUNK_SIZE) -> list[dict]:
    # Strip markdown heading symbols and blank lines
    clean_lines = []
    for line in text.splitlines():
        line = line.strip().lstrip("#").strip()
        if line:
            clean_lines.append(line)

    # Join everything into one word list and slice
    words = " ".join(clean_lines).split()

    chunks = []
    for i in range(0, len(words), chunk_size):
        content = " ".join(words[i : i + chunk_size])
        chunks.append({
            "chunk_index": len(chunks),
            "content": content,
        })

    return chunks

def build_chunk_text(chunk: dict) -> str:
    return chunk["content"]


def prepare_chunks(url: str = GITHUB_RAW_URL, chunk_size: int = CHUNK_SIZE) -> list[dict]:
    """Load and parse a source document into chunk dictionaries."""
    clean_text = load_document(url)
    return parse_word_chunks(clean_text, chunk_size=chunk_size)