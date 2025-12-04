"""Query agent: ties classifier, expander, semantic search, and reranker together."""
from .query_classifier import classify_query
from .query_expander import expand_query
from .semantic_search import SemanticSearch
from .reranker import rerank
from database.db import SessionLocal
from database import crud

class QueryAgent:
    def __init__(self, company_sector_map=None, embed_model="all-mpnet-base-v2", dim=768, index_path=None):
        self.map = company_sector_map or {}
        self.search = SemanticSearch(embed_model, dim, index_path)

    def _fetch_news_texts(self, ids):
        session = SessionLocal()
        texts = {}
        for nid in ids:
            try:
                obj = crud.get_news_by_id(session, int(nid))
                if obj:
                    texts[str(nid)] = obj.title or obj.text or ""
            except Exception:
                texts[str(nid)] = ""
        session.close()
        return texts

    def process(self, q: str, k: int = 10):
        qtype = classify_query(q)
        expanded = expand_query(q, self.map)
        # query semantic search for each expanded term and merge
        results = self.search.query(q, k=k)
        # attach text/snippet for reranking
        ids = [r.get("id") for r in results]
        texts = self._fetch_news_texts(ids)
        candidates = []
        for r in results:
            cid = str(r.get("id"))
            candidates.append({"id": cid, "score": r.get("score"), "text": texts.get(cid, "")})

        reranked = rerank(candidates, query=q)
        return {"query": q, "type": qtype, "expanded": expanded, "results": reranked}
