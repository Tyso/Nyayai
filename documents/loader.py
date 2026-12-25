import io
import fitz
from PIL import Image
from fastapi import HTTPException

def render_upload(file):
    raw = file.file.read(10 * 1024 * 1024 + 1)
    if len(raw) > 10 * 1024 * 1024:
        raise HTTPException(413, 'Maximum 10 MB')
    try:
        if raw.startswith(b'%PDF'):
            with fitz.open(stream=raw, filetype='pdf') as d:
                if len(d) > 10:
                    raise ValueError()
                imgs = [p.get_pixmap(matrix=fitz.Matrix(1.2, 1.2)).tobytes('png') for p in d]
        else:
            im = Image.open(io.BytesIO(raw))
            im.thumbnail((1800, 1800))
            b = io.BytesIO()
            im.convert('RGB').save(b, format='PNG')
            imgs = [b.getvalue()]
    except Exception:
        raise HTTPException(400, 'Invalid document or more than 10 pages')
    return imgs
