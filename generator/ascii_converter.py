from PIL import Image

from .config import ASCII_RAMP


def luminance_to_character(luminance: int) -> str:
    luminance = max(0, min(255, luminance))

    max_index = len(ASCII_RAMP) - 1

    index = int(
        ((255 - luminance) / 255) * max_index
    )

    return ASCII_RAMP[index]


def image_to_ascii(image: Image.Image) -> list[str]:
    """
    Convert the processed grayscale image to ASCII and remove
    common empty columns around the portrait.

    Internal spaces are preserved so facial structure is unchanged.
    """

    if image.mode != "L":
        image = image.convert("L")

    width, height = image.size
    pixels = image.load()

    raw_rows = []

    for y in range(height):
        characters = []

        for x in range(width):
            characters.append(
                luminance_to_character(pixels[x, y])
            )

        raw_rows.append("".join(characters))

    return trim_ascii_columns(raw_rows)


def trim_ascii_columns(rows: list[str]) -> list[str]:
    """
    Remove columns that are empty across every ASCII row.

    This removes unnecessary whitespace around the portrait
    without changing the face/body itself.
    """

    if not rows:
        return []

    width = max(len(row) for row in rows)

    normalized_rows = [
        row.ljust(width)
        for row in rows
    ]

    left = width
    right = -1

    for row in normalized_rows:
        for index, character in enumerate(row):

            if character != " ":
                left = min(left, index)
                right = max(right, index)

    if right < left:
        return [""]

    return [
        row[left:right + 1].rstrip()
        for row in normalized_rows
    ]


def get_ascii_dimensions(
    rows: list[str],
) -> tuple[int, int]:

    if not rows:
        return 0, 0

    return (
        max(len(row) for row in rows),
        len(rows),
    )


def ascii_to_text(rows: list[str]) -> str:
    return "\n".join(rows)