# repo-hygiene-report

Offline checker for a small explicit repository baseline: README, LICENSE,
.gitignore, pyproject.toml, and a GitHub test workflow.

```sh
python -m pip install .
repo-hygiene-report --format json .
```

Exit 0 is clean, 1 has gaps, 2 is an invalid root.
