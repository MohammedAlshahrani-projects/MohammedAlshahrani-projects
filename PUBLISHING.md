# Publish the portfolio

In repository Settings → Pages, choose Deploy from a branch, main, /docs, then Save. Expected URL: https://mohammedalshahrani-projects.github.io/MohammedAlshahrani-projects/ . The URL becomes live only after GitHub Pages builds successfully.

## Run tests locally

From the repository root, on Bash:

```bash
for project in projects/*; do (cd "$project" && python -m unittest discover -s tests -v) || exit 1; done
```
