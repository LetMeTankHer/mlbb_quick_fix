from pathlib import Path
import shutil
import zipfile


# =========================================================
# Configuration
# =========================================================

PROJECT_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = PROJECT_DIR.parent
ZIP_NAME = "MLBB_QuickFix.zip"

# Folders/files that should never go into the release ZIP
EXCLUDED_DIRS = {
    "__pycache__",
    ".git",
    ".vscode",
}

EXCLUDED_FILES = {
    ".DS_Store",
}

EXCLUDED_SUFFIXES = {
    ".pyc",
    ".pyo",
}


# =========================================================
# Remove Python cache
# =========================================================

def clean_python_cache():

    removed_dirs = 0
    removed_files = 0

    for path in PROJECT_DIR.rglob("__pycache__"):
        if path.is_dir():
            shutil.rmtree(path)
            removed_dirs += 1

    for path in PROJECT_DIR.rglob("*"):
        if path.is_file() and path.suffix.lower() in EXCLUDED_SUFFIXES:
            path.unlink()
            removed_files += 1

    print(
        f"Cleaned: {removed_dirs} __pycache__ folder(s), "
        f"{removed_files} compiled Python file(s)"
    )


# =========================================================
# Create ZIP
# =========================================================

def create_zip():

    zip_path = OUTPUT_DIR / ZIP_NAME

    # Remove old ZIP
    if zip_path.exists():
        zip_path.unlink()

    with zipfile.ZipFile(
        zip_path,
        "w",
        compression=zipfile.ZIP_DEFLATED
    ) as zip_file:

        for path in PROJECT_DIR.rglob("*"):

            # Skip directories
            if path.is_dir():
                continue

            relative_path = path.relative_to(PROJECT_DIR)

            # Skip excluded directories
            if any(
                part in EXCLUDED_DIRS
                for part in relative_path.parts
            ):
                continue

            # Skip excluded files
            if path.name in EXCLUDED_FILES:
                continue

            # Skip compiled Python files
            if path.suffix.lower() in EXCLUDED_SUFFIXES:
                continue

            # Keep the add-on folder inside the ZIP
            archive_path = Path(PROJECT_DIR.name) / relative_path

            zip_file.write(
                path,
                archive_path
            )

    print(f"\nCreated: {zip_path}")
    return zip_path


# =========================================================
# Main
# =========================================================

if __name__ == "__main__":

    print("=" * 50)
    print("MLBB QuickFix - Add-on Packaging")
    print("=" * 50)

    clean_python_cache()

    zip_path = create_zip()

    print("=" * 50)
    print("Packaging complete!")
    print(f"ZIP: {zip_path}")
    print("=" * 50)