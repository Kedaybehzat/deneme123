import re
import unicodedata


def normalize_unicode(text: str) -> str:
    """NFC normalizasyonu uygular."""
    return unicodedata.normalize("NFC", text)


def collapse_whitespace(text: str) -> str:
    """Çoklu boşluk/tab/newline'ı tek boşluğa indirger, satır başı/sonu temizlenir."""
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def remove_special_characters(text: str, keep_punctuation: bool = True) -> str:
    """
    Kontrol karakterlerini ve yazdırılamaz karakterleri kaldırır.
    keep_punctuation=True ise noktalama işaretleri korunur.
    """
    if keep_punctuation:
        pattern = r"[^\w\s\.,!?;:()\-\'\"\n]"
    else:
        pattern = r"[^\w\s\n]"
    return re.sub(pattern, "", text, flags=re.UNICODE)
