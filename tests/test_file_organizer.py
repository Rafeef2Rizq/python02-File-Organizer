from pathlib import Path
from main import get_file_extension, get_category, get_file_hash, find_duplicates, organize_files, scan_directory


def test_get_file_extenstion():
    file = Path("report.PDF")
    result = get_file_extension(file)
    assert result == ".pdf"


def test_file_without_extension():
    file = Path("report")
    result = get_file_extension(file)
    assert result == ""


def test_get_category_image():
    file = Path("photo.jpg")
    result = get_category(file)
    assert result == "Images"


def test_get_category_unknown_extension():
    file = Path("photo.ccc")
    result = get_category(file)
    assert result == "Others"


def test_get_file_hash(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("Hello world")
    result = get_file_hash(file)
    assert len(result) == 64


def test_same_content_same_hash(tmp_path):
    file1 = tmp_path / "first.txt"
    file2 = tmp_path / "second.txt"
    file1.write_text("Hello world")
    file2.write_text("Hello world")
    result1 = get_file_hash(file1)
    result2 = get_file_hash(file2)
    assert len(result1) == len(result2)


def test_find_duplicates(tmp_path):
    file1 = tmp_path / "first.txt"
    file2 = tmp_path / "second.txt"
    file3 = tmp_path / "third.txt"
    file1.write_text("Hello world")
    file2.write_text("Hello world")
    file3.write_text("Hello people")
    result1 = get_file_hash(file1)
    result2 = get_file_hash(file2)
    result3 = get_file_hash(file3)
    assert result1 == result2
    assert result1 != result3


def test_find_duplicates_output(tmp_path, capsys):
    file1 = tmp_path / "first.txt"
    file2 = tmp_path / "second.txt"
    file3 = tmp_path / "third.txt"
    file1.write_text("Hello world")
    file2.write_text("Hello world")
    file3.write_text("Hello people")
    find_duplicates(tmp_path)
    captured = capsys.readouterr()
    assert "first.txt" in captured.out


def test_organize_files_dry_run(tmp_path, capsys):
    file1 = tmp_path / "photo.jpg"
    images_folder = tmp_path / "Images"
    file1.write_text("I am Rafif")
    organize_files(tmp_path, dry_run=True)
    assert file1.exists()
    assert not images_folder.exists()


def test_organize_files_actual_move(tmp_path):
    file = tmp_path / "photo.jpg"
    file.write_text("I am Rafif")
    organize_files(tmp_path, dry_run=False)
    images_folder = tmp_path / "Images"
    moved_file = images_folder / "photo.jpg"

    assert not file.exists()
    assert moved_file.exists()


def test_scan_directory(tmp_path):
    file = tmp_path / "report.pdf"
    file.write_text("I am Rafif")

    result = scan_directory(tmp_path)

    assert ".pdf:1" in result
    assert "Total file: 1" in result


def test_scan_directory_invalid_path(tmp_path):
    file = tmp_path / "no-folder"
    result = scan_directory(file)
    assert result == "Invaild folder"


def test_organize_files_skip_existing_file(tmp_path):
    # Create source file
    source_file = tmp_path / "photo.jpg"
    source_file.write_text("new content")

    # Create destination folder and existing file
    images_folder = tmp_path / "Images"
    images_folder.mkdir()

    existing_file = images_folder / "photo.jpg"
    existing_file.write_text("old content")

    # Run organizer
    organize_files(tmp_path)

    # Verify existing file was not overwritten
    assert existing_file.read_text() == "old content"

    # Verify source file still exists
    assert source_file.exists()
    assert source_file.read_text() == "new content"
