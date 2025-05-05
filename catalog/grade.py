"""What a good answer is, as code: the same yes or no every time."""
import re

FORBIDDEN = re.compile(r"stayline|interface|\bAPI\b|version|\.py\b", re.IGNORECASE)


def owner_letter(text):
    """The rules of the company that can be checked without an opinion."""
    lines = [line.strip("*_ >") for line in text.strip().splitlines() if line.strip()]
    whole = " ".join(lines)
    return {
        "subject": bool(re.search(r"your bookings: ", whole, re.IGNORECASE)),
        "safe or not": bool(re.search(r"bookings? (are|is|were|stay|remain)", whole)),
        "last line": "extension 40" in whole,
        "no technical word": not FORBIDDEN.search(whole),
        "short": len(whole.split()) <= 110,
    }


def clear_writing(text):
    """A short, friendly text without a wall of words."""
    sentences = [part for part in re.split(r"[.!?]\s", text) if part.strip()]
    longest = max(len(part.split()) for part in sentences)
    return {"short": len(text.split()) <= 90, "no long sentence": longest <= 28}


GRADERS = {"owner-letter": owner_letter, "clear-writing": clear_writing}
