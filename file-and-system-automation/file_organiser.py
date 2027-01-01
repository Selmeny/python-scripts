import shutil
from datetime import datetime
from pathlib import Path

# Modify the path as needed
TARGET_FOLDER = Path.home() / "Downloads"


def main():
    print(f"Organising folder: {TARGET_FOLDER}")
    print(f"Time started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    moved_files = organise_by_extension(TARGET_FOLDER)

    print(f"\nFinished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total files moved: {len(moved_files)}")


def organise_by_extension(folder):
    """
    Move files in the given folder to subfolders based on their extension.
    """
    moved_files = []

    if not folder.exists() or not folder.is_dir():
        print(f"Error: '{folder}' is not a valid folder.")
        return moved_files

    for item in folder.iterdir():
        # Skip directories and hidden files
        if item.is_dir() or item.name.startswith("."):
            continue

        # Get the extension without the dot (".")
        ext = item.suffix.lower().lstrip(".") or "no_extension"
        dest_folder = folder / ext

        # Create the destination folder if it does not exist
        dest_folder.mkdir(exist_ok=True)

        # Move the file
        dest_path = dest_folder / item.name
        try:
            shutil.move(str(item), str(dest_path))
            moved_files.append((item.name, dest_folder.name))
            print(f"Moved: {item.name} -> {ext}/")
        except Exception as e:
            print(f"Could not move {item.name}: {e}")

    return moved_files


if __name__ == "__main__":
    main()
