from __future__ import annotations

import re
import unicodedata


_WS = re.compile(r"\s+")


def normalize_text(text: str) -> str:
    """
    Minimal document normalization for this lab (RET-02 supporting).

    - Unicode NFKC
    - Collapse whitespace
    - Strip ends
    """
    text = unicodedata.normalize("NFKC", text)
    text = text.replace("\u00a0", " ")
    text = _WS.sub(" ", text).strip()
    return text
