# Godot Developer Toolkit

An early-stage collection of dependency-free Python utilities for Godot developers. Requires Python 3.9 or newer.

## Features
- Create timestamped ZIP backups excluding generated caches.
- Inspect project file counts and sizes by extension without modifying files.

## Usage
From the repository root:

```sh
python tools/backup.py /path/to/game /path/to/backups
python tools/project_check.py /path/to/game
python -m unittest discover -s tests -v
```

See [usage documentation](docs/usage.md) and [contribution guidelines](CONTRIBUTING.md). Close Godot before backing up. Archives may include sensitive local files; review them before sharing.

## Status
Development preview; no stable release yet. Performance monitoring and save-game tools are proposed future features, not implemented.
