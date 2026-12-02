# Day 17 – RAG Chunking Strategy

## Objective
Choose a chunking strategy for Retrieval-Augmented Generation (RAG) and configure chunk size and overlap.

## Source Document
docs/dashboard_documentation.md

- Document length: 3,686 characters
- Chunk size: 500 characters
- Chunk overlap: 50 characters

## Strategies Compared

### 1. Character Text Splitter
- Splits text using fixed character boundaries.
- Produced 9 chunks.
- Can split words, sentences, headings, or tables at inconvenient positions.
- Useful when strict chunk lengths are required.

### 2. Recursive Character Text Splitter
- Attempts to split at paragraph, line, and word boundaries.
- Falls back to smaller separators when necessary.
- Produced 9 chunks.
- Preserves document structure better in many cases.

## Comparison

| Measurement | Character | Recursive |
|---|---:|---:|
| Document characters | 3,686 | 3,686 |
| Chunk size | 500 | 500 |
| Overlap | 50 | 50 |
| Chunk count | 9 | 9 |

Although both strategies produced 9 chunks, their boundaries differed.

The character splitter split the database path across chunks. The recursive splitter preferred meaningful text boundaries.

## Chunking Concepts

- Chunk size controls the maximum preferred length of each chunk.
- Overlap repeats a small portion of text between adjacent chunks.
- Overlap helps preserve context when information spans two chunks.

## Strategy Selection

For general Markdown documents, recursive splitting is a good starting strategy because it attempts to preserve paragraphs and sentences.

Document-specific splitting is useful when document structure, such as headings or pages, should be preserved.

Semantic splitting is useful when chunks should follow changes in meaning rather than fixed character counts.

## Conclusion

The experiment demonstrated fixed-size and recursive text splitting using LangChain.

The recursive splitter is the preferred starting strategy for this Markdown document because it creates more meaningful boundaries while keeping chunks within the configured size.
