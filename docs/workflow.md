# Workflow

## 1. Prepare Truthful Source Material

Fill the files in `master/` with verified career facts. The AI assistant should
only use information from these files and the existing CV or cover letter.

## 2. Save the Job Post

Create a folder:

```text
applications/YYYY-MM-DD-company-role/
```

Save the job post as:

```text
job-post.md
```

## 3. Tailor the Application

Use the prompt in:

```text
scripts/tailor_application.md
```

The output should include:

- tailored CV source
- tailored cover-letter source
- strategy notes
- interview-prep notes
- Notion tracker entry

## 4. Compile PDFs

Run:

```bash
./scripts/compile.sh cv/main.tex
./scripts/compile.sh cover-letter/main.tex
```

## 5. Commit the Version Used

Commit the exact files used for that application:

```bash
git add .
git commit -m "Tailor application for Example Robotics"
```

## 6. Update Notion

Use `scripts/notion_update.py` if credentials are configured, or copy the
generated `notion-entry.md` manually.
