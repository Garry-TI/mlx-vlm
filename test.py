# mlx_vlm/io/pdf_io.py
from typing import List, Optional
from PIL import Image
import io

def pdf_to_images(path: str, dpi: int = 200, max_pages: Optional[int] = None) -> List[Image.Image]:
    """
    Render a PDF to a list of PIL Images using PyMuPDF (fitz).
    """
    try:
        import fitz  # PyMuPDF
    except Exception as e:
        raise ImportError(
            "PyMuPDF is required for pdf_to_images. Install with: pip install pymupdf"
        ) from e

    images: List[Image.Image] = []
    zoom = dpi / 72.0
    mat = fitz.Matrix(zoom, zoom)

    with fitz.open(path) as doc:
        n = len(doc) if max_pages is None else min(len(doc), max_pages)
        for i in range(n):
            page = doc[i]
            pix = page.get_pixmap(matrix=mat, alpha=False)
            img = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
            images.append(img)
    return images


