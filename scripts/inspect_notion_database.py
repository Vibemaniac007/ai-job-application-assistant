#!/usr/bin/env python3
"""Print property names and types from the configured Notion database."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from urllib import error, request


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV_PATH = PROJECT_ROOT / ".env"
NOTION_VERSION = "2022-06-28"


def load_env_file(env_path: Path) -> None:
    """Load KEY=value lines from .env without printing secrets."""
    if not env_path.exists():
        return

    for line in env_path.read_text(encoding="utf-8").splitlines():
        clean_line = line.strip()
        if not clean_line or clean_line.startswith("#") or "=" not in clean_line:
            continue
        key, value = clean_line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def main() -> int:
    """Fetch Notion database metadata and print the schema."""
    load_env_file(ENV_PATH)

    token = os.getenv("NOTION_TOKEN")
    database_id = os.getenv("NOTION_DATABASE_ID")

    if not token or not database_id:
        print("Missing NOTION_TOKEN or NOTION_DATABASE_ID in .env")
        return 2

    api_url = f"https://api.notion.com/v1/databases/{database_id}"
    http_request = request.Request(
        api_url,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
        },
        method="GET",
    )

    try:
        with request.urlopen(http_request, timeout=30) as response:
            database = json.loads(response.read().decode("utf-8"))
    except error.HTTPError as exc:
        details = exc.read().decode("utf-8")
        print(f"Notion API error {exc.code}: {details}")
        return 2

    print("Notion database properties:")
    for name, details in database["properties"].items():
        property_type = details["type"]
        print(f"- {name}: {property_type}")

        if property_type in {"select", "status"}:
            options = details[property_type].get("options", [])
            option_names = [option["name"] for option in options]
            print(f"  options: {', '.join(option_names)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
