from pydantic import BaseModel, Field
from typing import Optional, Dict, Any


class AnalyzeRequest(BaseModel):
    document_id: str = Field(..., description="Unique identifier for the document")
    file_path: str = Field(..., description="Path to the file in storage")
    user_id: str = Field(..., description="ID of the requesting user")


class DocumentMeta(BaseModel):
    file_type: str
    file_size_bytes: int
    page_count: Optional[int] = None
    extra: Dict[str, Any] = {}


class AnalyzeResponse(BaseModel):
    document_id: str
    raw_text: str
    clean_text: str
    language: str
    meta: DocumentMeta
