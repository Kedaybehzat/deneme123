import io
from typing import Tuple

import pdfplumber

from app.adapters.storage_adapter import StorageAdapter


class DocumentParser:
    """
    Dosya tipine göre text extraction yapar.
    Desteklenen: PDF
    Stub: Image (OCR)
    """

    PDF_EXTENSIONS = {".pdf"}
    IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".tiff", ".bmp", ".webp"}

    def __init__(self, storage_adapter: StorageAdapter):
        self._storage = storage_adapter

    def parse(self, file_path: str) -> Tuple[str, int]:
        """
        Returns:
            (raw_text, page_count)  — image dosyaları için page_count=1
        Raises:
            ValueError: Desteklenmeyen dosya tipi.
            RuntimeError: Parse başarısız.
        """
        ext = self._storage.extension(file_path)
        raw_bytes = self._storage.read_bytes(file_path)

        if ext in self.PDF_EXTENSIONS:
            return self._parse_pdf(raw_bytes)
        elif ext in self.IMAGE_EXTENSIONS:
            return self._parse_image(file_path)
        else:
            raise ValueError(f"Unsupported file type: '{ext}'")

    def _parse_pdf(self, raw_bytes: bytes) -> Tuple[str, int]:
        try:
            pages_text = []
            with pdfplumber.open(io.BytesIO(raw_bytes)) as pdf:
                page_count = len(pdf.pages)
                for page in pdf.pages:
                    text = page.extract_text()
                    if text:
                        pages_text.append(text)
        except Exception as exc:
            raise RuntimeError(f"PDF parse failed: {exc}") from exc

        raw_text = "\n\n".join(pages_text)
        if not raw_text.strip():
            raise ValueError("PDF parsed successfully but extracted text is empty.")
        return raw_text, page_count

    def _parse_image(self, file_path: str) -> Tuple[str, int]:
        raise NotImplementedError("OCR not implemented")
