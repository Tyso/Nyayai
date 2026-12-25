"""Normalize whitespace without changing legal wording."""
def clean_text(text):
    return ' '.join(text.split())
