#!/usr/bin/env python3
"""Write api_id/api_hash from the environment into ApiCredentials/Config.swift.

Used by CI right before xcodebuild. The values come from TG_API_ID and
TG_API_HASH and are never printed. The modified file must not be committed.
"""
import os
import re
import sys
from pathlib import Path

CONFIG = Path("packages/ApiCredentials/Sources/ApiCredentials/Config.swift")


def fail(message: str) -> None:
    print(f"inject_api_credentials: {message}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    api_id = os.environ.get("TG_API_ID", "").strip()
    api_hash = os.environ.get("TG_API_HASH", "").strip()
    if not api_id.isdigit():
        fail("TG_API_ID is missing or not a number")
    if not re.fullmatch(r"[0-9a-fA-F]{32}", api_hash):
        fail("TG_API_HASH is missing or not 32 hex characters")

    source = CONFIG.read_text()
    source, id_count = re.subn(
        r"(static var apiId\s*:\s*Int32\s*\{\s*return\s+)\d+",
        lambda m: m.group(1) + api_id,
        source,
    )
    source, hash_count = re.subn(
        r'(static var apiHash\s*:\s*String\s*\{\s*return\s+")[0-9a-fA-F]*(")',
        lambda m: m.group(1) + api_hash + m.group(2),
        source,
    )
    if id_count != 1 or hash_count != 1:
        fail(f"expected one apiId and one apiHash in {CONFIG}, found {id_count} and {hash_count}")
    CONFIG.write_text(source)
    print(f"inject_api_credentials: wrote api_id and api_hash into {CONFIG}")


if __name__ == "__main__":
    main()
