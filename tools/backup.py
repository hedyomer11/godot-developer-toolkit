"""Create a ZIP backup of a Godot project, excluding generated caches."""
import argparse
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from datetime import datetime, timezone


def backup(project: Path, destination: Path) -> Path:
    project = project.resolve()
    destination = destination.resolve()
    if not (project / 'project.godot').is_file():
        raise ValueError('Select a folder containing project.godot')
    if destination == project or project in destination.parents:
        raise ValueError('Backup destination must be outside the project')
    destination.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    output = destination / f'{project.name}-{stamp}.zip'
    try:
        with ZipFile(output, 'x', compression=ZIP_DEFLATED) as archive:
            for path in sorted(project.rglob('*')):
                relative = path.relative_to(project)
                if any(part in {'.git', '.godot', '.import'} for part in relative.parts):
                    continue
                if path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(project):
                    archive.write(path, relative.as_posix())
    except Exception:
        output.unlink(missing_ok=True)
        raise
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    print(backup(args.project, args.destination))
