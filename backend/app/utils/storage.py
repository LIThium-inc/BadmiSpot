"""File storage helpers."""

from pathlib import Path
from uuid import uuid4


def build_public_file_url(media_url_path: str, filename: str) -> str:
    """Return a public URL for a stored file."""

    normalized_prefix = media_url_path.rstrip("/")
    return f"{normalized_prefix}/{filename}"


def build_unique_filename(original_name: str) -> str:
    """Build a collision-resistant filename while preserving the extension."""

    suffix = Path(original_name).suffix.lower()
    return f"{uuid4().hex}{suffix}"

