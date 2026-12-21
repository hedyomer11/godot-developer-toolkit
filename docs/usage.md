# Godot Developer Toolkit — backup utility

Early development version. Requires Python 3.9 or newer; no third-party dependencies.

From the repository root:

```sh
python tools/backup.py "/path/to/game" "/path/to/backups"
```

Choose a project folder containing project.godot and a destination outside that folder. The tool creates a timestamped ZIP archive and excludes .git, .godot and .import directories and symbolic links. It does not upload files. Other files, including local secrets, may be included; inspect archives before sharing them.

To restore, extract the ZIP into a new empty directory and open project.godot in Godot. Close Godot before backing up to avoid inconsistent files.

Run tests with:

```sh
python -m unittest discover -s tests -v
```

Report reproducible problems through GitHub Issues. Do not attach private projects or credentials.
