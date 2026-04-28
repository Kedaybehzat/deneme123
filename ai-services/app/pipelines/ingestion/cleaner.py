from app.utils.text import normalize_unicode, collapse_whitespace, remove_special_characters


class TextCleaner:
    """Ham metni normalize eder ve temizler."""

    def clean(self, raw_text: str) -> str:
        text = normalize_unicode(raw_text)
        text = remove_special_characters(text, keep_punctuation=True)
        text = collapse_whitespace(text)
        return text
