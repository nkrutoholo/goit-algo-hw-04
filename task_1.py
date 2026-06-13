import argparse
import shutil
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(
        description='Recursively copy files from source dir into dest dir, '
                    'sorted into subfolders by file extension.'
    )
    parser.add_argument('source', help='path to source directory')
    parser.add_argument(
        'dest',
        nargs='?',
        default='dist',
        help="path to destination directory (default: 'dist')",
    )
    return parser.parse_args()


def copy_file(file_path: Path, dest_root: Path):
    try:
        file_suff = file_path.suffix[1:]
        if not file_suff:
            file_suff = 'unknown'
        target_dir = dest_root / file_suff
        target_dir.mkdir(parents=True, exist_ok=True)
        target_file = target_dir / file_path.name
        counter = 1
        while target_file.exists():
            target_file = target_dir / f'{file_path.stem}_{counter}{file_path.suffix}'
            counter += 1
        shutil.copy(file_path, target_file)
    except OSError:
        print(f'Something wrong with file')


def process_directory(path: Path, dest_root: Path):
    for el in path.iterdir():
        if el.is_dir():
            process_directory(el, dest_root)
        if el.is_file():
            copy_file(el, dest_root)


def main():
    args = parse_args()
    source = Path(args.source)
    dest = Path(args.dest)

    if not source.exists() or not source.is_dir():
        print(f'Error: source directory not found: {source}')
        return

    dest.mkdir(parents=True, exist_ok=True)
    process_directory(source, dest)
    print(f'Done. Files copied from {source} into {dest}, sorted by extension.')


if __name__ == '__main__':
    main()
