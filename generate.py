from generator.ascii_converter import image_to_ascii
from generator.config import PORTRAIT_PATH, validate_config
from generator.image_processor import process_image
from generator.svg_builder import write_svg_files


def main():
    print("=" * 60)
    print("GitHub Profile Banner Generator")
    print("=" * 60)

    validate_config()

    print("\n[1/3] Processing portrait...")

    processed_image = process_image(PORTRAIT_PATH)

    print(
        f"Processed portrait: "
        f"{processed_image.width} x {processed_image.height}"
    )

    print("\n[2/3] Converting portrait to ASCII...")

    ascii_rows = image_to_ascii(processed_image)

    print(f"Generated {len(ascii_rows)} ASCII rows.")

    print("\n[3/3] Generating SVG files...")

    write_svg_files(ascii_rows)

    print("\nGeneration completed successfully.")
    print("Created:")
    print("output/dark.svg")
    print("output/light.svg")


if __name__ == "__main__":
    main()