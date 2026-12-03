# Install the Colab CLI

Use Linux or macOS. On Windows, run the Bash commands in WSL. The CLI
requires Python 3.12 or later. This repository requires Python 3.14 or later.

In this repository, install the dependencies and check the CLI with `uv`.

```bash
uv sync
uv run colab version
uv run colab --help
```

For a standalone install, check `colab version` and `colab --help`. If the CLI
is missing, install it with `uv tool install google-colab-cli`.
If `uv` is unavailable, use a Python virtual environment.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install google-colab-cli
```
