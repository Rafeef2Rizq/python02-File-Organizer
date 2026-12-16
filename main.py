from pathlib import Path
import shutil
import hashlib
import logging
import argparse

logging.basicConfig(
    filename="organizer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

folder = Path("sample-files")

categories = {
    "Images": [".jpg", ".jpeg", ".png"],
    "Documents": [".pdf", ".txt", ".csv"],
    "Code": [".py", ".js", ".html", ".css"],
    "Archives": [".zip", ".rar", ".7z"],
    "Videos": [".mp4", ".mkv", ".mov"],
    "Audio": [".mp3", ".wav", ".flac"],
    "Others": []

}


def get_file_extension(file: Path) -> str:

    suffix_file = file.suffix.lower()
    return suffix_file


def scan_directory(folder: Path) -> str:
    files = []

    if folder.exists() and folder.is_dir():
        for file in folder.iterdir():
            if file.is_file():
                files.append(file)

        classification_result = classify_files(files)
        result = "File Classification\n-------------------\n"
        for extension, count in classification_result.items():
            result += f"{extension}:{count}\n "
        result += f"Total file: {len(files)}"
        logging.info(f"Scanned {len(files)} files")
        return result

    else:
        logging.warning(f"Invalid directory: {folder}")
        return "Invaild folder"


def classify_files(files: list[Path]) -> dict[str, int]:
    extensions = {}
    for file in files:
        extension = get_file_extension(file)
        if extension == "":
            extension = "No Extension"
        if extension in extensions:
            extensions[extension] += 1

        else:
            extensions[extension] = 1

    return extensions


def get_category(file: Path) -> str:
    extension = get_file_extension(file)

    for category, extensions in categories.items():
        if extension in extensions:
            return category
    return "Others"


def create_category_folders(folder: Path) -> None:
    for category in categories:
        category_folder = folder / category
        category_folder.mkdir(exist_ok=True)


def organize_files(folder: Path, dry_run: bool = False) -> None:
    logging.info("Starting file organization")
    if not dry_run:
        create_category_folders(folder)
    for file in folder.iterdir():

        if file.is_file():
            category = get_category(file)
            destination = folder / category
            destination_file = destination / file.name

            try:
                if dry_run:
                    print(f"[DRY RUN] {file.name} -> {category}/")
                    logging.info(
                        f"[DRY RUN] Would move {file.name} to {category}")
                else:
                    if destination_file.exists():
                        logging.warning(
                            f"Skipped {file.name}: destination already exists")
                    else:
                        shutil.move(file, destination / file.name)
                        logging.info(f"Moved {file.name} to {category}")

            except OSError as error:
                logging.error(f"Failed to move {file.name}: {error}")

    logging.info("File organization completed")


def get_file_hash(file: Path) -> str:
    file_hash = hashlib.sha256()

    with file.open("rb") as f:
        chunk = f.read(4096)

        while chunk:
            file_hash.update(chunk)
            chunk = f.read(4096)

    hash_value = file_hash.hexdigest()
    return hash_value


def find_duplicates(folder: Path) -> None:
    file_hashes = {}

    for file in folder.iterdir():
        if file.is_file():
            try:
                hash_value = get_file_hash(file)
                if hash_value in file_hashes:
                    file_hashes[hash_value].append(file)
                else:
                    file_hashes[hash_value] = [file]
            except OSError as error:
                logging.error(f"Failed to read {file.name}: {error}")

    for hash_value, files in file_hashes.items():
        if len(files) > 1:
            print("Duplicate Group:")
            for duplicate in files:
                print(duplicate.name)
                print()


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Smart File Organizer"
    )
    parser.add_argument(
        "folder",
        help="Path to the folder to organize"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview file organization without moving files"
    )
    parser.add_argument(
        "--no-duplicates",
        action="store_true",
        help="Skip duplicate file detection"
    )
    parser.add_argument(
        "--version",
        action="version",
        version="Smart File Organizer 1.0.0"
    )
    args = parser.parse_args()
    return args


if __name__ == "__main__":
    args = parse_arguments()
    folder = Path(args.folder)
    logging.info("File Organizer started")

    if folder.exists() and folder.is_dir():
        print(scan_directory(folder))
        if not args.no_duplicates:
            find_duplicates(folder)

        organize_files(folder, dry_run=args.dry_run)
    else:
        logging.error(f"Invalid directory: {folder}")
        print(f"Error: '{folder}' is not a valid directory.")
        raise SystemExit(1)
