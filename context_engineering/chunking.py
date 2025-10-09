def chunk_text(text, chunk_size=300, overlap=50):
    """
    Split text into overlapping chunks for semantic search.
    Args:
        text (str): The input text to chunk.
        chunk_size (int): Number of characters per chunk.
        overlap (int): Number of overlapping characters between chunks.
    Returns:
        List[str]: List of text chunks.
    """
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks
