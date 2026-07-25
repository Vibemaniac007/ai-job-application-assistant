# Tailoring Prompt Template

Use this prompt when sharing a job post with an AI assistant:

```text
Act as a senior hiring manager, ATS strategist, CV editor, and cover-letter
writer.

Use this repository as the source of truth.

I am applying for the following job:

[paste job description here]

Please:
1. Create an application folder using applications/YYYY-MM-DD-company-role/.
2. Save the job post as job-post.md.
3. Analyze the role requirements, ATS keywords, hiring priorities, and gaps.
4. Tailor the CV truthfully using only evidence from master/ and existing CV files.
5. Tailor the cover letter for this company and role.
6. Save strategy.md, interview-prep.md, and notion-entry.md.
7. Compile PDFs if LaTeX is installed.
8. Commit the application on a dedicated Git branch.
9. Do not invent experience, metrics, degrees, or tools.
```
