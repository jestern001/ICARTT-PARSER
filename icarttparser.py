from pathlib import Path
from typing import List


data_dir = Path("data")


def walk(top_level) -> List[Path]:
    dirs: List[Path] = [top_level]
    files: List[Path] = []
    for dir in dirs:
        for item in dir.iterdir():
            if item.is_file():
                files.append(item)
            elif item.is_dir():
                dirs.append(item)
    return files


file_paths = walk(data_dir)


class ICARTT:
    def __init__(self, path: Path) -> None:
        self.path = path
        file_text = self.path.read_text()
        file_lines = file_text.split('\n')
        
        # get number of header lines
        first_line = file_lines[0]
        first_line_parts = first_line.replace(',', ' ').split()
        self.num_header_lines = int(first_line_parts[0])
        self.format_code = int(first_line_parts[1])

        # get PI
        self.pi = file_lines[1]

    def __str__(self) -> str:
        return f"""ICARTT file info:
Path: {self.path.name}
PI: {self.pi}
"""



for file_path in file_paths:
    with file_path.open() as file:
        ict = ICARTT(file_path)
        print(ict)
