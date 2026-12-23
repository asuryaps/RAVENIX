from __future__ import annotations
import questionary
from core.menu import CategoryMenu, ToolItem
from core.theme import print_info, print_warning
from core.utils import resolve_safe_file

def inspect_image_metadata() -> None:
    try: from PIL import Image
    except ImportError: print_warning("Install Pillow first."); return
    raw = questionary.text("Image path:").ask()
    if not raw: return
    with Image.open(resolve_safe_file(raw)) as img:
        print_info(f"Format: {img.format} | Size: {img.width}x{img.height} | EXIF tags: {len(img.getexif())}")

def inspect_document_metadata() -> None:
    try: from pypdf import PdfReader
    except ImportError: print_warning("Install pypdf first."); return
    raw = questionary.text("PDF path:").ask()
    if not raw: return
    r = PdfReader(str(resolve_safe_file(raw)))
    print_info(f"Pages: {len(r.pages)} | Metadata: {dict(r.metadata or {})}")

def get_category() -> CategoryMenu:
    return CategoryMenu("Privacy", "Image EXIF and PDF metadata", [
        ToolItem("Image & EXIF Metadata", "Inspect image info", inspect_image_metadata),
        ToolItem("PDF Document Metadata", "Inspect PDF info", inspect_document_metadata),
    ])
