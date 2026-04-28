# AI Document Ingestion & Parsing Service

PDF dosyalarını okuyup metin çıkaran, temizleyen ve dil tespiti yapan FastAPI servisi.

## Ne Yapar?

`POST /api/v1/analyze` endpoint'ine bir dosya yolu gönderirsin, servis:

1. Dosyayı diskten okur
2. PDF'den ham metni çıkarır (pdfplumber)
3. Metni normalize eder ve temizler
4. Dilin ne olduğunu tespit eder (langdetect)
5. Hepsini JSON olarak döner

## Proje Yapısı

```
ai-services/
├── main.py                          # FastAPI uygulaması, uygulama başlangıç noktası
├── requirements.txt                 # Bağımlılıklar
├── app/
│   ├── api/
│   │   └── analyze.py               # POST /api/v1/analyze endpoint'i
│   ├── pipelines/
│   │   └── ingestion/
│   │       ├── ingestion_pipeline.py  # Pipeline orkestrasyon — adımları sırayla çalıştırır
│   │       ├── file_loader.py         # Dosya tipi ve boyutunu okur
│   │       ├── parser.py              # PDF → ham metin dönüşümü (pdfplumber)
│   │       └── cleaner.py             # Metni normalize eder ve temizler
│   ├── adapters/
│   │   └── storage_adapter.py       # Dosya sistemi erişimi — ileride S3/GCS'e geçmek için değiştirilir
│   ├── schemas/
│   │   └── ingestion_schema.py      # Pydantic request/response modelleri
│   └── utils/
│       └── text.py                  # Unicode normalizasyonu, boşluk temizleme, özel karakter kaldırma
└── tests/
    ├── test_ingestion.py            # Entegrasyon testleri
    └── sample.pdf                   # Test için örnek PDF
```

## Kurulum ve Çalıştırma

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Swagger UI: `http://localhost:8000/docs`

Sağlık kontrolü: `http://localhost:8000/health`

## API Kullanımı

### POST /api/v1/analyze

**İstek:**
```json
{
  "document_id": "doc-001",
  "file_path": "/path/to/file.pdf",
  "user_id": "user-123"
}
```

**Yanıt:**
```json
{
  "document_id": "doc-001",
  "raw_text": "PDF'den çıkan ham metin...",
  "clean_text": "Temizlenmiş metin...",
  "language": "tr",
  "meta": {
    "file_type": "pdf",
    "file_size_bytes": 204800,
    "page_count": 3,
    "extra": { "user_id": "user-123" }
  }
}
```

**Hata Kodları:**

| Kod | Açıklama |
|-----|----------|
| 404 | Dosya bulunamadı |
| 422 | Desteklenmeyen dosya tipi veya metin boş |
| 501 | OCR henüz implemente edilmedi (görsel dosyalar) |
| 500 | Parse veya temizleme hatası |

## Desteklenen Dosya Tipleri

| Tip | Durum |
|-----|-------|
| PDF (`.pdf`) | Çalışıyor |
| Görsel (`.png`, `.jpg`, `.jpeg`, `.tiff`, `.bmp`, `.webp`) | Stub — OCR implemente edilmedi |

## Testleri Çalıştırma

```bash
cd ai-services
pytest tests/ -v
```

## Mimari Notlar

- **StorageAdapter** (`adapters/storage_adapter.py`): Tüm dosya okuma işlemleri buradan geçer. Şu an local disk kullanıyor. S3 veya GCS'e geçmek istersen sadece bu dosyayı güncelle; pipeline kodu değişmez.
- **IngestionPipeline** (`pipelines/ingestion/ingestion_pipeline.py`): FileLoader → Parser → Cleaner → langdetect sırasını orkestre eder.
- **TextCleaner** (`pipelines/ingestion/cleaner.py`): Unicode NFC normalizasyonu yapar, özel karakterleri kaldırır, fazla boşlukları temizler.
