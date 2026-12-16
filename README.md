# Smart File Organizer

A Python command-line tool that classifies files, organizes them into categorized folders, detects duplicate files using SHA-256 hashing, and provides a safe preview mode.

## Features

- **File Classification:** Count files by extension.
- **Automatic Organization:** Organize files into categories such as Images, Documents, Code, Videos, Audio, and Archives.
- **Duplicate Detection:** Identify files with identical content using SHA-256 hashing.
- **Memory-Efficient Hashing:** Process files in chunks instead of loading entire files into memory.
- **Safe File Handling:** Skip existing destination files to prevent accidental overwrites.
- **Dry Run Mode:** Preview file operations without moving files.
- **Logging:** Record operations, warnings, and errors.
- **Command-Line Interface:** Configure the tool using command-line arguments.
- **Unit Testing:** Test core functionality using pytest.

## Requirements

- Python 3.14 or later
- [uv](https://docs.astral.sh/uv/)

## Installation

Clone the repository:

```bash
git clone https://github.com/Rafeef2Rizq/python02-File-Organizer.git
cd smart-file-organizer
```

Install dependencies:

```bash
uv sync
```

## Usage

Run the organizer with a target directory:

```bash
uv run python main.py ./sample-files
```

### Command-Line Options

| Option | Description |
|---|---|
| `folder` | Target directory to process (required) |
| `--dry-run` | Preview operations without moving files |
| `--no-duplicates` | Skip duplicate file detection |
| `--version` | Display application version |
| `--help` | Display help information |

### Examples

Preview file organization:

```bash
uv run python main.py ./sample-files --dry-run
```

Organize files:

```bash
uv run python main.py ./sample-files
```

Skip duplicate detection:

```bash
uv run python main.py ./sample-files --no-duplicates
```

Display version:

```bash
uv run python main.py --version
```

## Running Tests

Run the test suite:

```bash
uv run python -m pytest -v
```

## Project Structure

```text
smart-file-organizer/
├── main.py
├── tests/
│   └── test_file_organizer.py
├── sample-files/
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md
```

## Technologies

- Python
- pathlib
- hashlib (SHA-256)
- shutil
- logging
- argparse
- pytest
- uv

## License

MIT License
