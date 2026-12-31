# Artifacts

Small, final results worth keeping in Git: the tables behind a number quoted in a document, and what they mean.

- One folder per result: `<name>/README.md` says what was run, on which data, with which settings, and links to the run; the tables (`.csv` or `.json`) sit beside it.
- `.gitignore` lets only `.md`, `.csv` and `.json` files in, so weights, datasets, caches and images stay out. Keep a table under about 1 MB. No personal data and no text you may not publish.
- A finished table is not edited: a new run gets a new folder.

Full run outputs stay in `experiments/`: its `runs/` folders, and `evaluation/` for eval sets, answers and judge outputs.
