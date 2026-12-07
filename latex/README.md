# Report and presentation (LaTeX)

This folder holds your report (`report.tex`) and your presentation (`slides.tex`).
It is self-contained: you can upload it to Overleaf as it is and it builds with nothing else.

| File | What it is for |
| --- | --- |
| `config/metadata.tex` | Your details: name, group, title, repository URL. **Start here.** |
| `report.tex` | Main file of the report (no need to edit it) |
| `report/*.tex` | One report section per file: this is where you write |
| `slides.tex` | The presentation, about 10 slides |
| `figures/own/` | Your screenshots and photos |
| `figures/course/` | Course diagrams you can reuse |
| `references.bib` | Bibliography |
| `config/common.tex` | Shared style (no need to edit it) |
| `generated/` | Created by a script from git. **Do not edit it and do not commit it.** |

While you write, the template shows blue instruction boxes and red
**[To do: …]** marks. Before you submit, set `\instructionsfalse` in
`config/metadata.tex` and check that no To do mark is left.

## Git is the official version

What counts is what is in your GitHub repository. Overleaf is only a
convenient editor. Every PDF shows in its footer the git version it was built
from (for example `lab6-3-g1a2b3c4`); if it says *draft*, it was not built from git.

## Option A: free Overleaf account (upload and download a zip)

1. Prepare the zip (from the root of the repository):

   ```
   scripts/overleaf-pack.sh
   ```

2. In Overleaf: **New project → Upload project** and choose `overleaf-upload.zip`.
   Go to **Menu → Main document** and choose `report.tex` or `slides.tex`.
3. Write in Overleaf.
4. When you finish a session, download the source: **Menu → Download → Source**.
5. Bring the changes into git and commit:

   ```
   scripts/overleaf-unpack.sh ~/Downloads/<project>.zip
   git diff latex
   git add latex
   git commit -m "report: tests section"
   git push
   ```

The script protects you from two mistakes:

- If you have uncommitted changes in `latex/`, it stops before touching anything.
- If you changed a file in git after creating the Overleaf project and Overleaf
  still has the old version, it tells you which files and stops, so your change
  is not undone. Copy that change into Overleaf, or start a new project with
  `scripts/overleaf-pack.sh`.

The simplest approach: write the report only in Overleaf and sync at the end
of each session.

## Option B: Overleaf with git integration (premium account)

If your Overleaf account has git integration, the project's integration
options (Git) give you a clone URL. Use it to bring changes back instead of the zip:

```
git clone <overleaf-url> /tmp/overleaf
scripts/overleaf-unpack.sh /tmp/overleaf
```

Do not use Overleaf's GitHub synchronisation on this repository: Overleaf does
not support submodules (the repository has `buildroot/` as a submodule) and it
would link the whole repository, not only this folder.

## Option C: on your PC

With TeX Live installed (`latexmk` and `biber`):

```
scripts/latex-build.sh        # leaves report.pdf and slides.pdf in latex/build/
```

## Submission

1. Check that everything is in git: `git status` shows no changes.
2. Create and push the submission tag:

   ```
   git tag submission
   git push origin submission
   ```

3. GitHub Actions builds both PDFs and publishes them in the `submission`
   *Release* of your repository, with the version in the file name. Those are
   the PDFs that are assessed.
