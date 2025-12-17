import os
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

def build_or_load_vectorstore(persist_dir: str, embed_model: str, chunks: list[str]) -> Chroma:
    embed = HuggingFaceEmbeddings(model_name=embed_model)
    if os.path.exists(persist_dir) and os.listdir(persist_dir):
        return Chroma(persist_directory=persist_dir, embedding_function=embed)
    vs = Chroma.from_texts(chunks, embedding=embed, persist_directory=persist_dir)
    vs.persist()
    return vs
