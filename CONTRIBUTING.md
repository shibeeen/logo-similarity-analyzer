# Contributing to Logo Similarity Analyzer

Start with an [open issue](https://github.com/shibeeen/logo-similarity-analyzer/issues). Check for an existing pull request before starting. If you have a different idea, describe the behavior you want and a small example that shows why it matters.

## Run the upload tests

Fork the project and create a topic branch. Until the tests land on master, use contributor-setup as your starting point for upload changes. From the repository root on macOS or Linux, run these commands.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install Flask
python -m unittest discover -s tests -v
~~~

On Windows, activate the environment with `.venv\Scripts\Activate.ps1` in PowerShell. The tests replace the scorer with a mock and save uploads in a temporary directory. They check input validation, duplicate filenames and cleanup. They do not measure model accuracy.

## Check a change by hand

For model or interface changes, install the dependencies with `python -m pip install -r requirements.txt` and run `python app.py`. Open http://127.0.0.1:5000 and compare two images you made yourself. Try the same image twice, then change one image. Record what you expected and what you observed. The first run may download model weights.

## Submit a focused pull request

- Link the issue and explain how to reproduce the original behavior.
- Include a regression test for a bug fix, or before-and-after screenshots for a visual change.
- List the checks you ran and any you could not run.
- Keep uploaded images, virtual environments, caches and model weights out of the commit.
