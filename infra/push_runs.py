"""Upload every file under runs/ to the bucket."""

from pathlib import Path

from infra.storage import push

for path in Path("runs").rglob("*"):
    if path.is_file():
        print("pushed", push(path))
