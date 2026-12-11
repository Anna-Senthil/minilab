import os

import pytest

from infra.storage import pull, push

pytestmark = pytest.mark.skipif(
    not os.environ.get("AWS_ACCESS_KEY_ID"), reason="no storage credentials"
)


def test_round_trip(tmp_path):
    src = tmp_path / "blob.bin"
    data = os.urandom(1024 * 1024)
    src.write_bytes(data)
    key = push(src, "tests/blob.bin")
    out = pull(key, tmp_path / "out.bin")
    assert out.read_bytes() == data
