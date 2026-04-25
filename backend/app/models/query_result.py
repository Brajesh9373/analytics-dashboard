"""Pydantic model for query results returned by the API."""
from pydantic import BaseModel
from typing import List, Dict, Any

class QueryResult(BaseModel):
    result_id: str
    rows_preview: List[Dict[str, Any]]
    total_rows: int
