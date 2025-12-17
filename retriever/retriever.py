from typing import List
from langchain_community.vectorstores import Chroma

def retrieve(vs: Chroma, query: str, k: int = 3) -> List[str]:
    hits = vs.similarity_search(query, k=k)
    return [h.page_content for h in hits]
                                            