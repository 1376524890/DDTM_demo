#!/usr/bin/env python3
"""Download and verify the four official MNIST IDX archives.

Files are stored in data/raw/mnist/, which is ignored by Git. Existing files
must match the published SHA-256 and byte length; a mismatch fails immediately.
"""

from __future__ import annotations

import argparse
import hashlib
from pathlib import Path
from urllib.request import Request, urlopen


BASE_URL = "https://storage.googleapis.com/cvdf-datasets/mnist/"

FILES = {
    "train-images-idx3-ubyte.gz": (
        9_912_422,
        "440fcabf73cc546fa21475e81ea370265605f56be210a4024d2ca8f203523609",
    ),
    "train-labels-idx1-ubyte.gz": (
        28_881,
        "3552534a0a558bbed6aed32b30c495cca23d567ec52cac8be1a0730e8010255c",
    ),
    "t10k-images-idx3-ubyte.gz": (
        1_648_877,
        "8d422c7b0a1c1c79245a5bcf07fe86e33eeafee792b84584aec276f5a2dbc4e6",
    ),
    "t10k-labels-idx1-ubyte.gz": (
        4_542,
        "f7ae60f92e00ec6debd23a6088c31dbd2371eca3ffa0defaefb259924204aec6",
    ),
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_file(path: Path, expected_size: int, expected_sha256: str) -> None:
    actual_size = path.stat().st_size
    actual_sha256 = sha256_file(path)
    if actual_size != expected_size or actual_sha256 != expected_sha256:
        raise RuntimeError(
            f"MNIST file verification failed: {path}; "
            f"size={actual_size}, sha256={actual_sha256}"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Download and verify official MNIST files")
    parser.add_argument("--data-dir", default="data/raw/mnist")
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    data_dir.mkdir(parents=True, exist_ok=True)

    for filename, (expected_size, expected_sha256) in FILES.items():
        target = data_dir / filename
        if target.exists():
            verify_file(target, expected_size, expected_sha256)
            print(f"verified existing: {target}")
            continue

        partial = data_dir / f"{filename}.download"
        request = Request(
            BASE_URL + filename,
            headers={"User-Agent": "DDTM-demo-MNIST-dataset-setup"},
        )
        with urlopen(request, timeout=120) as response, partial.open("wb") as output:
            while chunk := response.read(1024 * 1024):
                output.write(chunk)

        verify_file(partial, expected_size, expected_sha256)
        partial.replace(target)
        print(f"downloaded and verified: {target}")


if __name__ == "__main__":
    main()
