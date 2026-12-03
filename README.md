# Google Colab CLI skill

A compact skill that teaches AI agents to use the
[Google Colab CLI](https://github.com/googlecolab/google-colab-cli) through examples.
It covers installation, login, scripts, notebooks, files, and runtime cleanup.

Start with the [main skill instructions](skills/google-colab-cli/SKILL.md).
Follow the link for the task you want to perform.

## Install the skill

Copy `skills/google-colab-cli` into the skills directory used by your agent.
Keep its `references`, `scripts`, and `agents` directories with it. You can
also give an agent the path to `SKILL.md` directly.

For example, you can ask the agent to run a training job.

> Use the google-colab-cli skill to run train.py on a Colab T4. Help me sign in,
> download the model, and stop the runtime when the work is complete.

## Install the CLI

Use Linux, macOS, or Linux in WSL on Windows for these Bash commands.
The CLI requires Python 3.12 or later. This repository requires Python 3.14
or later.

With `uv`, install this repository's dependencies.

```bash
uv sync
uv run colab version
uv run colab --help
```

For a standalone install, use `uv tool install google-colab-cli`. If `uv` is
unavailable, use a Python virtual environment.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install google-colab-cli
colab version
```

## Authenticate

For browser sign-in, use `colab --auth oauth2 sessions` on the CLI host.
In this repository, use `uv run colab --auth oauth2 sessions`. If the agent
needs to know where the CLI runs, it asks you. Open the printed link in your
browser, choose your Google account, and review the request. If you
control the terminal, paste Google's one-time code at the prompt. If the
agent controls it, the agent gives you the clickable link and submits the
code you return to that same prompt. The session list confirms access
without allocating a runtime. [Sign-in instructions](skills/google-colab-cli/references/authentication.md)

The CLI saves the login in your OS keyring. On a host without a usable
keyring, you can use Application Default Credentials (ADC). To reuse an
existing refresh token on another host, supply `COLAB_REFRESH_TOKEN` to the
skill's import helper through a private environment variable. The helper can
save the credential in the destination keyring or in a private ADC file.
[Credential reuse](skills/google-colab-cli/references/remote-auth.md)

## Sources and scope

The 2026-12-03 review used the published Colab CLI 0.8.0 package and its
tagged source. The checks were static and required no credentials or runtime.
[PyPI release](https://pypi.org/project/google-colab-cli/0.8.0/) ·
[Upstream source](https://github.com/googlecolab/google-colab-cli/tree/v0.8.0)

This is an independent skill. It is not an official Google product.

## License

[Apache License 2.0](LICENSE).
