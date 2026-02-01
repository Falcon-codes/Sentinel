SLANG_MAP = {
    "abeg": "please",
    "wetin": "what",
    "taya": "tired",
    "una": "you all",
    "don": "have",
    "sweet": "good",
    "die": "very much",
    "fix am": "fix it",
    "go do am": "will do it",
    "sabi": "know",
    "wahala": "trouble",
    "nawa": "serious",
    "comot": "leave",
    "no dey": "is not",
    "dey": "is",
    "shikena": "that is all"
}

def normalize_slang(text: str) -> str:
    words = text.split()
    normalized = [SLANG_MAP.get(word.lower(), word) for word in words]
    return " ".join(normalized)
