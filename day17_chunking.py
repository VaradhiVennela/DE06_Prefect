from pathlib import Path
from langchain_text_splitters import (
    CharacterTextSplitter,
    RecursiveCharacterTextSplitter,
)

# Source document
SOURCE_FILE = Path("docs/dashboard_documentation.md")

# Chunking configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

if not SOURCE_FILE.exists():
    raise FileNotFoundError(f"Source document not found: {SOURCE_FILE}")

text = SOURCE_FILE.read_text(encoding="utf-8")

# 1. Fixed-size character splitter
character_splitter = CharacterTextSplitter(
    separator="",
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
)

character_chunks = character_splitter.split_text(text)

# 2. Recursive character splitter
recursive_splitter = RecursiveCharacterTextSplitter(
    chunk_size=CHUNK_SIZE,
    chunk_overlap=CHUNK_OVERLAP,
    separators=["\n\n", "\n", " ", ""],
)

recursive_chunks = recursive_splitter.split_text(text)

# Display comparison
print("\nDAY 17 - RAG CHUNKING COMPARISON")
print("=" * 45)
print(f"Source document: {SOURCE_FILE}")
print(f"Document characters: {len(text)}")
print(f"Chunk size: {CHUNK_SIZE}")
print(f"Chunk overlap: {CHUNK_OVERLAP}")
print("-" * 45)
print(f"Character splitter chunks: {len(character_chunks)}")
print(f"Recursive splitter chunks: {len(recursive_chunks)}")

# Inspect first three chunks and their boundaries
for name, chunks in [
    ("CHARACTER SPLITTER", character_chunks),
    ("RECURSIVE SPLITTER", recursive_chunks),
]:
    print(f"\n{name}")
    print("-" * 45)

    for index, chunk in enumerate(chunks[:3], start=1):
        print(f"\nChunk {index}")
        print(f"Length: {len(chunk)}")
        print(f"Start: {chunk[:100]!r}")
        print(f"End:   {chunk[-100:]!r}")

# Save complete comparison
output_file = Path("day17_chunking_results.txt")

with output_file.open("w", encoding="utf-8") as file:
    file.write("DAY 17 - RAG CHUNKING COMPARISON\n")
    file.write("=" * 50 + "\n")
    file.write(f"Source: {SOURCE_FILE}\n")
    file.write(f"Document characters: {len(text)}\n")
    file.write(f"Chunk size: {CHUNK_SIZE}\n")
    file.write(f"Chunk overlap: {CHUNK_OVERLAP}\n\n")

    for name, chunks in [
        ("CHARACTER SPLITTER", character_chunks),
        ("RECURSIVE SPLITTER", recursive_chunks),
    ]:
        file.write(f"\n{name}\n")
        file.write("-" * 50 + "\n")
        file.write(f"Total chunks: {len(chunks)}\n\n")

        for index, chunk in enumerate(chunks, start=1):
            file.write(f"CHUNK {index} (Length: {len(chunk)})\n")
            file.write(chunk + "\n\n")

print(f"\nFull results saved to: {output_file}")
