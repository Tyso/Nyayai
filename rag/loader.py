"""Load searchable PDF pages and preserve source metadata."""
import fitz

def load_pages(entries):
    for entry in entries:
        if not entry['url'].startswith('https://'):
            raise ValueError('HTTPS source required')
        with fitz.open(entry['path']) as document:
            for number, page in enumerate(document, 1):
                yield {'title': entry['title'], 'url': entry['url'],
                       'page': number, 'text': page.get_text()}
