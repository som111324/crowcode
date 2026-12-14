from pathlib import Path


def list_files(directory: str = "."):
    files = []

    for path in Path(directory).iterdir():
        files.append(str(path))

    return files



def read_file(path: str) -> str:
    with open(path, "r") as file:
        return file.read()


def search_code(query: str, directory: str = ".") -> list:
    results = []
    for path in Path(directory).rglob("*"):
        if path.is_file():
            try:
                for line_number, line in enumerate(path.read_text().splitlines(), start=1):
                    if query in line:
                        results.append(f"{path}:{line_number}: {line.strip()}")
            except Exception:
                pass
    return results

def write_file(path: str, content: str) -> str:
    with open(path, "w") as file:
        file.write(content)
    return f"Successfully wrote to {path}"


def edit_file(path: str, old_text: str, new_text: str) -> str   :
    with open(path, "r") as file:
        content = file.read()

    if old_text not in content:
        return "The text to replace was not found."

    content = content.replace(old_text, new_text, 1)

    with open(path, "w") as file:
        file.write(content)

    return f"Successfully edited {path}"