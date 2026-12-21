"""Back up a user-selected Godot save-data folder without modifying it."""
import argparse
from pathlib import Path
from datetime import datetime, timezone
from zipfile import ZipFile, ZIP_DEFLATED

def backup_saves(source: Path, destination: Path) -> Path:
    source, destination = source.resolve(), destination.resolve()
    if not source.is_dir():
        raise ValueError('Save folder does not exist')
    if destination == source or source in destination.parents:
        raise ValueError('Destination must be outside save folder')
    destination.mkdir(parents=True, exist_ok=True)
    output = destination / ('saves-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ') + '.zip')
    with ZipFile(output, 'x', compression=ZIP_DEFLATED) as archive:
        try:
            for path in sorted(source.rglob('*')):
                if path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(source):
                    archive.write(path, path.relative_to(source).as_posix())
        except Exception:
            archive.close()
            output.unlink(missing_ok=True)
            raise
    return output

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    print(backup_saves(args.source, args.destination))
