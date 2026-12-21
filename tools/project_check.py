"""Report Godot project file counts and sizes without modifying files."""
import argparse
import json
from pathlib import Path

def inspect_project(project: Path) -> dict:
    project = project.resolve()
    if not (project / 'project.godot').is_file():
        raise ValueError('Folder must contain project.godot')
    counts = {}
    total = 0
    for path in project.rglob('*'):
        relative = path.relative_to(project)
        if any(part in {'.git', '.godot', '.import'} for part in relative.parts):
            continue
        if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(project):
            continue
        suffix = path.suffix.lower() or '(no extension)'
        counts[suffix] = counts.get(suffix, 0) + 1
        total += path.stat().st_size
    return {'project': project.name, 'files': sum(counts.values()), 'bytes': total, 'by_extension': counts}

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    args = parser.parse_args()
    print(json.dumps(inspect_project(args.project), indent=2, sort_keys=True))
