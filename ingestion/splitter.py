from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_docs(raw_docs: list[str], chunk_size: int = 500, chunk_overlap: int = 100) -> list[str]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    chunks: list[str] = []
    for d in raw_docs:
        chunks.extend(splitter.split_text(d))
    return chunks

