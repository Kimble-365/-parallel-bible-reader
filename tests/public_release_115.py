"""Verify deployed Pages bytes for the release selected by the root route."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin
import argparse
import hashlib
import os
import time
import urllib.request

from release_version import preflight, published_version, release_paths


ROOT = Path(__file__).resolve().parents[1]
BASE = "https://kimble-365.github.io/-parallel-bible-reader/"
SHA = os.environ.get("GITHUB_SHA", "local-release-verification")


def fetch(path: str) -> bytes:
    request = urllib.request.Request(
        urljoin(BASE, path) + "?verify=" + SHA,
        headers={
            "Cache-Control": "no-cache",
            "User-Agent": "ParallelBibleReader-release-verification",
        },
    )
    with urllib.request.urlopen(request, timeout=45) as response:
        if response.status != 200:
            raise AssertionError(f"HTTP {response.status}: {path}")
        return response.read()


def verify_deployed_release() -> None:
    version = preflight(ROOT)
    app = ROOT / "releases" / f"v{version}"
    expected_root = (ROOT / "index.html").read_bytes()
    deadline = time.monotonic() + 300
    while True:
        try:
            if fetch("index.html") == expected_root:
                break
        except Exception as error:
            print("Deployment pending:", str(error), flush=True)
        if time.monotonic() >= deadline:
            raise RuntimeError(
                "The current Pages root did not reach the expected commit within five minutes"
            )
        time.sleep(10)

    paths = release_paths(ROOT, version)

    def check(path: str) -> str:
        expected_hash = hashlib.sha256((ROOT / path).read_bytes()).digest()
        until = time.monotonic() + 180
        while True:
            try:
                data = fetch(path)
                if hashlib.sha256(data).digest() == expected_hash:
                    return path
                problem = AssertionError(
                    "Published bytes have not reached this commit: " + path
                )
            except Exception as error:
                problem = error
            if time.monotonic() >= until:
                raise problem
            time.sleep(5)

    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(check, sorted(paths)))

    deployed_version = published_version(fetch("index.html").decode("utf-8"))
    if deployed_version != version:
        raise AssertionError(
            f"live root routes to {deployed_version}; expected release {version}"
        )
    print(
        f"PASS: live Pages root is {version}; {len(results)} public files returned "
        "HTTP 200 and matched repository bytes, including every current-release "
        "file, shared historical resources, and prior release regression assets; "
        f"verification commit {SHA}",
        flush=True,
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--preflight",
        action="store_true",
        help="check the root route, release marker, workflow configuration, and asset tree without network access",
    )
    args = parser.parse_args()
    version = preflight(ROOT)
    if args.preflight:
        count = len(release_paths(ROOT, version))
        print(f"PASS: published release preflight is consistent: v{version}; {count} files queued")
        return
    verify_deployed_release()


if __name__ == "__main__":
    main()
