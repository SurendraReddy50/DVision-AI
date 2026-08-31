import subprocess
import sys
from pathlib import Path


def process_pdf(pdf_path):
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    output_dir = Path("output")

    command = [
        "mineru",
        "-p", str(pdf_path),
        "-o", str(output_dir),
        "-b", "pipeline"
    ]

    print(f"Processing: {pdf_path}")

    subprocess.run(command, check=True)

    print("MinerU processing completed.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python process.py <pdf_path>")
        sys.exit(1)

    process_pdf(sys.argv[1])