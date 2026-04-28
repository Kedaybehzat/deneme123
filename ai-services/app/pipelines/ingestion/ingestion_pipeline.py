from langdetect import detect, LangDetectException

from app.adapters.storage_adapter import StorageAdapter
from app.pipelines.ingestion.file_loader import FileLoader
from app.pipelines.ingestion.parser import DocumentParser
from app.pipelines.ingestion.cleaner import TextCleaner
from app.schemas.ingestion_schema import AnalyzeResponse, DocumentMeta


class IngestionPipeline:
    """
    Tam ingestion akışı:
      1. FileLoader  → meta bilgi topla
      2. DocumentParser → ham text çıkar
      3. TextCleaner → temizle
      4. langdetect  → dil tespiti
    """

    def __init__(self, storage_adapter: StorageAdapter):
        self._loader = FileLoader(storage_adapter)
        self._parser = DocumentParser(storage_adapter)
        self._cleaner = TextCleaner()

    def run(self, document_id: str, file_path: str, user_id: str) -> AnalyzeResponse:
        file_type = self._loader.get_file_type(file_path)
        file_size = self._loader.get_file_size(file_path)

        raw_text, page_count = self._parser.parse(file_path)

        clean_text = self._cleaner.clean(raw_text)

        if not clean_text:
            raise ValueError("Text is empty after cleaning.")

        try:
            language = detect(clean_text)
        except LangDetectException:
            language = "unknown"

        meta = DocumentMeta(
            file_type=file_type,
            file_size_bytes=file_size,
            page_count=page_count,
            extra={"user_id": user_id},
        )

        return AnalyzeResponse(
            document_id=document_id,
            raw_text=raw_text,
            clean_text=clean_text,
            language=language,
            meta=meta,
        )
