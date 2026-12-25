from pathlib import Path

def delete_files(folder, extension):
    folder = Path(folder)
    extension = extension.lower().lstrip(".")

    count = 0

    for file in folder.rglob("*"):
        if file.is_file() and file.suffix.lower() == f".{extension}":
            try:
                file.unlink()
                count += 1
                print(f"Deleted: {file}")
            except OSError as e:
                print(f"Error: {file} | {e}")

    print(f"\nTotal deleted: {count}")


delete_files(r"C:\Users\PR\Documents\GitHub\khamenei-speeches-data", "json")