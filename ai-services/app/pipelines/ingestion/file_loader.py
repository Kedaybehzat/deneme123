from app.adapters.storage_adapter import StorageAdapter


class FileLoader:
    """Storage adapter üzerinden dosya meta bilgilerini toplar."""

    def __init__(self, storage_adapter: StorageAdapter):
        self._storage = storage_adapter

    def get_file_type(self, file_path: str) -> str:
        return self._storage.extension(file_path).lstrip(".")

    def get_file_size(self, file_path: str) -> int:
        return self._storage.file_size(file_path)
