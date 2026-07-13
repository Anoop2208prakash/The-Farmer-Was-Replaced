from pathlib import Path

from PIL import Image, ImageEnhance, ImageOps

from .config import (
    ASCII_CHAR_WIDTH,
    ASCII_COLS,
    ASCII_LINE_HEIGHT,
    AUTOCONTRAST_CUTOFF,
    CONTRAST,
    GAMMA,
)


def load_image(image_path: Path) -> Image.Image:
    """Load the portrait and convert it to grayscale."""

    if not image_path.exists():
        raise FileNotFoundError(
            f"Portrait image was not found: {image_path}"
        )

    try:
        with Image.open(image_path) as source:
            return source.convert("L")

    except Exception as error:
        raise RuntimeError(
            f"Unable to open portrait image: {image_path}"
        ) from error


def apply_gamma(image: Image.Image) -> Image.Image:
    """
    Lift shadows using gamma correction.

    GAMMA < 1 makes darker facial details easier to distinguish.
    """

    if GAMMA <= 0:
        raise ValueError("GAMMA must be greater than zero.")

    lookup_table = [
        round(((pixel / 255.0) ** GAMMA) * 255)
        for pixel in range(256)
    ]

    return image.point(lookup_table)


def enhance_image(image: Image.Image) -> Image.Image:
    """Apply gamma correction, autocontrast, and contrast enhancement."""

    processed = apply_gamma(image)

    processed = ImageOps.autocontrast(
        processed,
        cutoff=AUTOCONTRAST_CUTOFF,
    )

    processed = ImageEnhance.Contrast(processed).enhance(
        CONTRAST
    )

    return processed


def calculate_ascii_rows(
    image: Image.Image,
    cols: int = ASCII_COLS,
) -> int:
    """
    Calculate portrait height using the dimensions of monospace characters.

    This prevents the ASCII portrait from appearing vertically stretched.
    """

    if cols <= 0:
        raise ValueError("ASCII column count must be greater than zero.")

    width, height = image.size

    if width <= 0 or height <= 0:
        raise ValueError("Portrait image has invalid dimensions.")

    aspect_ratio = height / width

    character_ratio = ASCII_CHAR_WIDTH / ASCII_LINE_HEIGHT

    rows = round(
        cols * aspect_ratio * character_ratio
    )

    return max(1, rows)


def resize_for_ascii(
    image: Image.Image,
    cols: int = ASCII_COLS,
) -> Image.Image:
    """Resize the processed portrait to the final ASCII grid."""

    rows = calculate_ascii_rows(image, cols)

    return image.resize(
        (cols, rows),
        Image.Resampling.LANCZOS,
    )


def process_image(
    image_path: Path,
    cols: int = ASCII_COLS,
) -> Image.Image:
    """
    Complete portrait processing pipeline.

    portrait
        -> grayscale
        -> gamma correction
        -> autocontrast
        -> contrast enhancement
        -> ASCII-grid resize
    """

    image = load_image(image_path)

    image = enhance_image(image)

    image = resize_for_ascii(image, cols)

    return image