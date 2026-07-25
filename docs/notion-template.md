# Notion Job Tracker Template

Create a Notion database with these properties.

| Property Name | Type | Purpose |
| --- | --- | --- |
| Position | Title | Job title or role name |
| Company | Text | Company name |
| Industry | Select | Domain such as Robotics, Automotive, AI, Manufacturing |
| Application Status | Status | Current application stage |
| Applied | Date | Date submitted |
| Application Link | URL | Job posting link |
| Notes | Text | CV path, cover-letter path, Git commit, tailoring notes |

## Recommended Status Options

- Not applied
- Applied
- In progress
- Preparing Interview
- Interview
- Rejected
- Done

## Recommended Industry Options

- Robotics
- Automation
- Artificial Intelligence
- Automotive
- Manufacturing
- Research and Development
- Information Technology
- Healthcare
- Energy

## Notion Integration Steps

1. Create an internal Notion integration.
2. Copy the integration token.
3. Share the database with the integration.
4. Copy the database ID from the full database URL.
5. Copy `.env.example` to `.env`.
6. Add `NOTION_TOKEN` and `NOTION_DATABASE_ID`.
7. Run `python3 scripts/inspect_notion_database.py`.
8. Run `python3 scripts/notion_update.py` with one test entry.

Never commit `.env`.
