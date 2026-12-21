# Godot Developer Toolkit

[![Python tests](https://github.com/hedyomer11/godot-developer-toolkit/actions/workflows/tests.yml/badge.svg)](https://github.com/hedyomer11/godot-developer-toolkit/actions/workflows/tests.yml)

An early-stage collection of dependency-free Python utilities for Godot developers. Requires Python 3.9 or newer.

## Features
- Create timestamped ZIP backups excluding generated caches.
- Inspect project file counts and sizes by extension without modifying files.

- Back up a selected save-data folder into a ZIP archive.
- Experimental Godot 4 performance logging example (not engine-tested).

## Usage
From the repository root:

```sh
python tools/backup.py /path/to/game /path/to/backups
python tools/project_check.py /path/to/game
python tools/save_backup.py /path/to/saves /path/to/backups
python -m unittest discover -s tests -v
```

See [usage documentation](docs/usage.md) and [contribution guidelines](CONTRIBUTING.md). Close Godot before backing up. Archives may include sensitive local files; review them before sharing.

## Status
Development preview; no stable release yet. The save backup utility has automated tests; the performance example still requires testing in Godot. Attach examples/performance_monitor.gd to a Node in a Godot 4 test project to log FPS, object count and static memory. Close the game before backing up saves. Do not share archives containing private data.
