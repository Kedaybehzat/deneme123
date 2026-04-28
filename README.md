# deneme123

Bu repo, bir AI doküman işleme servisinin backend altyapısını içerir.

## Proje Yapısı

```
deneme123/
└── ai-services/        # FastAPI tabanlı doküman analiz servisi
```

## Servisler

### ai-services
PDF ve diğer dokümanları okuyup metin çıkaran, temizleyen ve dil tespiti yapan REST API servisi.

Detaylar için: [ai-services/README.md](ai-services/README.md)

## Hızlı Başlangıç

```bash
cd ai-services
pip install -r requirements.txt
uvicorn main:app --reload
```

API dokümantasyonu: `http://localhost:8000/docs`
