import sys
from pathlib import Path
from colorama import Fore, Style, init

init()

def show_structure(path: Path, indent=0):
    if not path.exists() or not path.is_dir():
        print("Invalid directory path")
        return

    for item in path.iterdir():
        prefix = " " * indent
        if item.is_dir():
            print(f"{prefix}{Fore.BLUE}{item.name}/{Style.RESET_ALL}")
            show_structure(item, indent + 4)
        else:
            print(f"{prefix}{Fore.YELLOW}{item.name}{Style.RESET_ALL}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python Task3.py <path_to_directory>")
    else:
        path = Path(sys.argv[1])
        show_structure(path)