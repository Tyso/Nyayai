"""Create overlapping chunks while retaining page citations."""
def chunk_pages(pages, size=220, overlap=40):
    if not 0 <= overlap < size:
        raise ValueError('Invalid chunk settings')
    for page in pages:
        words = page['text'].split()
        for start in range(0, len(words), size - overlap):
            yield {**page, 'text': ' '.join(words[start:start + size])}
            if start + size >= len(words):
                break
