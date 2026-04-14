from pathlib import Path
import shutil
import logging
import sys

# ---------------- ARGUMENTS ----------------
if len(sys.argv) < 3:
    print("Usage: python smart_file_sorter.py <source_folder> <target_folder>")
    sys.exit(1)

SOURCE_DIR = Path(sys.argv[1])
TARGET_DIR = Path(sys.argv[2])
# ------------------------------------------

# ---------------- LOGGING ------------------
LOG_DIR = TARGET_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "file_sorter.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
# ------------------------------------------

# ---------------- RULES --------------------
CATEGORIES = {
    "Technical_Docs": ["technical", "rpa", "flow", "documentation"],
    "Clients": ["client", "alixarx", "neighborhood", "correct rx"],
    "Pharmacy_Info": ["pharmacy", "services", "rx"]
}

SUPPORTED_EXTENSIONS = {
    ".docx", ".pdf", ".txt"
}
# ------------------------------------------

def determine_category(file_path: Path):
    filename = file_path.name.lower()

    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in filename:
                return category, keyword

    return "Other", None

def run_sorter():
    if not SOURCE_DIR.exists():
        logging.error(f"SOURCE NOT FOUND | {SOURCE_DIR}")
        print(f"❌ Source folder does not exist: {SOURCE_DIR}")
        return

    TARGET_DIR.mkdir(exist_ok=True)

    for file in SOURCE_DIR.iterdir():

        if not file.is_file():
            continue

        # Extension check
        if file.suffix.lower() not in SUPPORTED_EXTENSIONS:
            logging.warning(
                f"SKIPPED | {file.name} | Unsupported extension: {file.suffix}"
            )
            continue

        category, keyword = determine_category(file)
        destination = TARGET_DIR / category
        destination.mkdir(exist_ok=True)

        try:
            shutil.move(str(file), destination / file.name)

            if keyword:
                logging.info(
                    f"MOVED | {file.name} -> {category} | matched keyword: '{keyword}'"
                )
            else:
                logging.warning(
                    f"SKIPPED | {file.name} -> Other | no keyword match"
                )

            print(f"✅ {file.name} → {category}")

        except Exception as e:
            logging.error(
                f"FAILED | {file.name} | {str(e)}"
            )
            print(f"❌ Failed to move {file.name}")

if __name__ == "__main__":
    run_sorter()