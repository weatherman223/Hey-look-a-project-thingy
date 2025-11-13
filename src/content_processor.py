"""Content processor for handling text, PDFs, and images."""
import base64
from pathlib import Path
from typing import Dict, List, Union
from PyPDF2 import PdfReader
from PIL import Image
import io


class ContentProcessor:
    """Process various input types for AI consumption."""

    @staticmethod
    def process_text(text: str) -> Dict[str, str]:
        """Process plain text input."""
        return {
            "type": "text",
            "content": text
        }

    @staticmethod
    def process_pdf(pdf_path: str) -> Dict[str, Union[str, List[str]]]:
        """Extract text from PDF file."""
        try:
            reader = PdfReader(pdf_path)
            pages_text = []

            for page in reader.pages:
                text = page.extract_text()
                if text.strip():
                    pages_text.append(text)

            combined_text = "\n\n".join(pages_text)

            return {
                "type": "pdf",
                "content": combined_text,
                "pages": len(pages_text),
                "source": pdf_path
            }
        except Exception as e:
            raise ValueError(f"Error processing PDF: {str(e)}")

    @staticmethod
    def process_image(image_path: str) -> Dict[str, str]:
        """Process image file and convert to base64."""
        try:
            with Image.open(image_path) as img:
                # Convert to RGB if necessary
                if img.mode not in ('RGB', 'RGBA'):
                    img = img.convert('RGB')

                # Resize if too large (max 1568px on longest side for Claude)
                max_size = 1568
                if max(img.size) > max_size:
                    ratio = max_size / max(img.size)
                    new_size = tuple(int(dim * ratio) for dim in img.size)
                    img = img.resize(new_size, Image.Resampling.LANCZOS)

                # Convert to base64
                buffered = io.BytesIO()
                img_format = 'PNG' if image_path.lower().endswith('.png') else 'JPEG'
                img.save(buffered, format=img_format)
                img_base64 = base64.b64encode(buffered.getvalue()).decode()

                media_type = f"image/{'png' if img_format == 'PNG' else 'jpeg'}"

                return {
                    "type": "image",
                    "content": img_base64,
                    "media_type": media_type,
                    "source": image_path
                }
        except Exception as e:
            raise ValueError(f"Error processing image: {str(e)}")

    @staticmethod
    def process_file(file_path: str) -> Dict:
        """Auto-detect file type and process accordingly."""
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        suffix = path.suffix.lower()

        if suffix == '.pdf':
            return ContentProcessor.process_pdf(file_path)
        elif suffix in ['.png', '.jpg', '.jpeg', '.gif', '.webp']:
            return ContentProcessor.process_image(file_path)
        elif suffix in ['.txt', '.md']:
            with open(file_path, 'r', encoding='utf-8') as f:
                return ContentProcessor.process_text(f.read())
        else:
            raise ValueError(f"Unsupported file type: {suffix}")
