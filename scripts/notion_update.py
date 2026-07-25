#!/usr/bin/env python3
"""Create one job-tracker entry in a Notion database.

The script is dependency-free and uses Python's standard library. It expects a
local .env file with NOTION_TOKEN and NOTION_DATABASE_ID.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, Optional
from urllib import error, request


PROJECT_ROOT = Path(__file__).resolve().parents[1]
ENV_PATH = PROJECT_ROOT / ".env"
NOTION_API_URL = "https://api.notion.com/v1/pages"
NOTION_VERSION = "2022-06-28"


def load_env_file(env_path: Path) -> None:
    """Load simple KEY=value entries from .env into environment variables."""
    if not env_path.exists():
        return

    for line in env_path.read_text(encoding="utf-8").splitlines():
        clean_line = line.strip()

        if not clean_line or clean_line.startswith("#") or "=" not in clean_line:
            continue

        key, value = clean_line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def require_notion_credentials() -> tuple[str, str]:
    """Return Notion credentials or stop with a clear error."""
    load_env_file(ENV_PATH)

    token = os.getenv("NOTION_TOKEN")
    database_id = os.getenv("NOTION_DATABASE_ID")

    if not token or not database_id:
        raise RuntimeError(
            "Missing Notion credentials. Copy .env.example to .env and fill "
            "NOTION_TOKEN and NOTION_DATABASE_ID."
        )

    return token, database_id


def rich_text(value: Optional[str]) -> list[dict]:
    """Create a Notion rich-text value."""
    if not value:
        return []
    return [{"text": {"content": value}}]


def title_text(value: str) -> list[dict]:
    """Create a Notion title value."""
    return [{"text": {"content": value}}]


def build_notes(args: argparse.Namespace) -> str:
    """Combine optional application details into the Notes column."""
    note_lines = [
        f"CV Used: {args.cv_used}",
        f"Cover Letter Used: {args.cover_letter_used}",
        f"Git Commit: {args.git_commit}",
        f"Git Branch: {args.git_branch}",
        f"Application Folder: {args.application_folder}",
        f"Key Requirements: {args.key_requirements}",
        f"Tailoring Strategy: {args.tailoring_strategy}",
        f"Interview Prep Notes: {args.interview_prep_notes}",
        f"Follow-up Date: {args.follow_up_date}",
    ]
    return "\n".join(line for line in note_lines if not line.endswith(": "))


def build_properties(args: argparse.Namespace) -> Dict[str, dict]:
    """Map command-line values to the recommended Notion template columns."""
    properties: Dict[str, dict] = {
        "Position": {"title": title_text(args.role)},
        "Company": {"rich_text": rich_text(args.company)},
        "Application Status": {"status": {"name": args.status}},
    }

    if args.industry:
        properties["Industry"] = {"select": {"name": args.industry}}

    if args.job_url:
        properties["Application Link"] = {"url": args.job_url}

    if args.date_applied:
        properties["Applied"] = {"date": {"start": args.date_applied}}

    notes = build_notes(args)
    if notes:
        properties["Notes"] = {"rich_text": rich_text(notes)}

    return properties


def create_notion_page(token: str, database_id: str, properties: Dict[str, dict]) -> dict:
    """Create one page in the configured Notion database."""
    payload = {
        "parent": {"database_id": database_id},
        "properties": properties,
    }

    http_request = request.Request(
        NOTION_API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Notion-Version": NOTION_VERSION,
        },
        method="POST",
    )

    try:
        with request.urlopen(http_request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except error.HTTPError as exc:
        details = exc.read().decode("utf-8")
        raise RuntimeError(f"Notion API error {exc.code}: {details}") from exc


def parse_args() -> argparse.Namespace:
    """Collect application details from terminal arguments."""
    parser = argparse.ArgumentParser(
        description="Create a Notion job-tracker entry for one application."
    )
    parser.add_argument("--company", required=True)
    parser.add_argument("--role", required=True)
    parser.add_argument("--job-url", default="")
    parser.add_argument("--status", default="Not applied")
    parser.add_argument("--industry", default="")
    parser.add_argument("--date-applied", default="")
    parser.add_argument("--cv-used", default="")
    parser.add_argument("--cover-letter-used", default="")
    parser.add_argument("--git-commit", default="")
    parser.add_argument("--git-branch", default="")
    parser.add_argument("--application-folder", default="")
    parser.add_argument("--key-requirements", default="")
    parser.add_argument("--tailoring-strategy", default="")
    parser.add_argument("--interview-prep-notes", default="")
    parser.add_argument("--follow-up-date", default="")
    return parser.parse_args()


def main() -> int:
    """Run the Notion update."""
    args = parse_args()

    try:
        token, database_id = require_notion_credentials()
        properties = build_properties(args)
        result = create_notion_page(token, database_id, properties)
    except RuntimeError as exc:
        print(f"Notion update failed: {exc}")
        return 2

    print("Notion page created successfully.")
    print(f"Page ID: {result.get('id', 'unknown')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
