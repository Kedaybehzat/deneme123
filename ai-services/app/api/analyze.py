from fastapi import APIRouter, HTTPException, status

from app.adapters.storage_adapter import StorageAdapter
from app.pipelines.ingestion.ingestion_pipeline import IngestionPipeline
from app.schemas.ingestion_schema import AnalyzeRequest, AnalyzeResponse

router = APIRouter()

_storage = StorageAdapter()
_pipeline = IngestionPipeline(_storage)


@router.post(
    "/analyze",
    response_model=AnalyzeResponse,
    status_code=status.HTTP_200_OK,
    summary="Ingest and parse a document",
)
def analyze(request: AnalyzeRequest) -> AnalyzeResponse:
    """
    Bir dokümanı okur, parse eder, temizler ve dil tespiti yapar.

    Hata durumları:
    - 404: Dosya bulunamadı
    - 422: Desteklenmeyen dosya tipi
    - 500: Parse veya temizleme hatası
    - 204 (body'de): Metin boş — 422 olarak döner
    """
    try:
        return _pipeline.run(
            document_id=request.document_id,
            file_path=request.file_path,
            user_id=request.user_id,
        )
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc))
    except NotImplementedError as exc:
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED, detail=str(exc)
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)
        )
    except RuntimeError as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc)
        )
