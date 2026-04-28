"""
Storage Adapter — tek erişim noktası.

Şu an local filesystem kullanıyor.
S3, GCS veya başka bir storage'a geçmek için sadece bu dosyayı güncelle;
pipeline kodu değişmez.
"""
import os
from pathlib import Path


class StorageAdapter:
    """Dosya sisteminden (veya ileride cloud storage'dan) ham byte okur."""

    def read_bytes(self, file_path: str) -> bytes:
        """
        Verilen path'teki dosyayı byte olarak döner.

        Raises:
            FileNotFoundError: Dosya bulunamazsa.
            IOError: Okuma sırasında başka bir hata olursa.
        """
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        if not path.is_file():
            raise FileNotFoundError(f"Path is not a file: {file_path}")
        return path.read_bytes()

    def file_size(self, file_path: str) -> int:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        return os.path.getsize(path)

    def extension(self, file_path: str) -> str:
        return Path(file_path).suffix.lower()
