# AI Job Application Assistant

AI-assisted workflow for tailoring job applications with a structured career
knowledge base, LaTeX CV and cover-letter templates, Git versioning, and optional
Notion tracker integration.

This repository is a public-safe template. It uses fake candidate details and
example application data so the workflow can be shared without exposing private
CVs, tokens, or job history.

## Why This Exists

Applying to jobs creates many small but important files: job descriptions,
tailored CVs, cover letters, notes, interview prep, and tracker entries. This
project keeps those materials organized and reproducible.

The core idea is simple:

1. Store truthful career facts in `master/`.
2. Paste a job description into an AI assistant.
3. Generate a tailored CV and cover letter from evidence, not invention.
4. Save each application as a versioned folder.
5. Optionally update a Notion job tracker.

## Features

- Public-safe example CV and cover-letter templates in LaTeX.
- Master knowledge files for profile, skills, projects, experience, and
  preferences.
- Per-application folder workflow.
- Local PDF compilation helper.
- Notion database schema inspector.
- Notion job tracker updater.
- Prompt template for AI-assisted tailoring.
- No private data required.

## Project Structure

```text
cv/
  main.tex
cover-letter/
  main.tex
master/
  profile.md
  experience.md
  projects.md
  skills.md
  achievements.md
  preferences.md
applications/
docs/
  notion-template.md
  workflow.md
examples/
  fake-job-post.md
scripts/
  compile.sh
  inspect_notion_database.py
  notion_update.py
  tailor_application.md
```

## Quick Start

Clone the project:

```bash
git clone https://github.com/Vibemaniac007/ai-job-application-assistant.git
cd ai-job-application-assistant
```

Compile the example CV:

```bash
./scripts/compile.sh cv/main.tex
```

Compile the example cover letter:

```bash
./scripts/compile.sh cover-letter/main.tex
```

## Optional Notion Setup

Create a Notion database using the template in:

```text
docs/notion-template.md
```

Then copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Fill:

```text
NOTION_TOKEN=your_notion_integration_token
NOTION_DATABASE_ID=your_database_id
```

Inspect your database schema:

```bash
python3 scripts/inspect_notion_database.py
```

Create a tracker entry:

```bash
python3 scripts/notion_update.py \
  --company "Example Robotics GmbH" \
  --role "Working Student Robotics Software" \
  --status "Not applied" \
  --industry "Robotics" \
  --job-url "https://example.com/job"
```

## AI Tailoring Prompt

Use:

```text
scripts/tailor_application.md
```

That prompt tells an AI assistant to act as a hiring manager, ATS strategist,
CV editor, and cover-letter writer while using only the evidence stored in this
repository.

## Privacy Notes

This public repo intentionally avoids:

- real phone numbers
- real addresses
- private job history
- Notion tokens
- Notion database IDs
- generated application PDFs

Use this as a template, then keep your personal version private.

## Licence

[MIT](LICENSE)
