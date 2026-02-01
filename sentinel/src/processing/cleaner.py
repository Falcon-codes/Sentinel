import re
from .slang_mapper import normalize_slang

class TextCleaner:
    def clean(self, text: str) -> str:
        # 1. Lowercase
        text = text.lower()
        
        # 2. Remove special chars (basic)
        text = re.sub(r'[^\w\s]', '', text)
        
        # 3. Slang Normalization
        text = normalize_slang(text)
        
        return text.strip()
