"""Object storage helpers: push a local file, pull a key."""

import os
from pathlib import Path

import boto3

BUCKET = os.environ.get("MINILAB_BUCKET", "minilab-data")


def _client():
    return boto3.client(
        "s3",
        endpoint_url=os.environ.get("AWS_ENDPOINT_URL"),
        region_name=os.environ.get("AWS_DEFAULT_REGION", "auto"),
    )


def push(path, key=None):
    """Upload a local file; the key defaults to its relative path."""
    path = Path(path)
    key = key or path.as_posix()
    _client().upload_file(str(path), BUCKET, key)
    return key


def pull(key, dest=None):
    """Download a key; the destination defaults to the same relative path."""
    dest = Path(dest or key)
    dest.parent.mkdir(parents=True, exist_ok=True)
    _client().download_file(BUCKET, key, str(dest))
    return dest
