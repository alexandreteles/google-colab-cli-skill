# Google Colab CLI skill

A compact skill that teaches AI agents to use the
[Google Colab CLI](https://github.com/googlecolab/google-colab-cli) through examples.
It covers installation, login, scripts, notebooks, files, and runtime cleanup.

The [skill](skills/google-colab-cli/SKILL.md) contains the main instructions.
The [remote authentication reference](skills/google-colab-cli/references/remote-auth.md)
adds the browser-code handoff and refresh-token reuse for cloud environments.

## Install the skill

Copy `skills/google-colab-cli` into the skills directory used by your agent.
Keep its `references` and `agents` directories with it. You can also give an
agent the path to `SKILL.md` directly.

Example request:

> Use the google-colab-cli skill to run train.py on a Colab T4. Help me sign in,
> download the model, and stop the runtime when the work is complete.

## Install the CLI

Use Linux, macOS, or Linux in WSL on Windows. Native Windows is not supported
by the CLI. The CLI requires Python 3.12 or later; this repository requires
Python 3.14 or later.

With `uv`, install this repository's dependency:

```bash
uv sync
uv run colab version
uv run colab --help
```

For a standalone install, use `uv tool install google-colab-cli`. If `uv` is
not available, use a Python virtual environment:

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install google-colab-cli
colab version
```

## Authenticate

Run `uv run colab --auth oauth2 sessions` (or omit `uv run` for a standalone
install). Open the printed link, sign in with the correct Google account,
approve access, and paste Google's authorization code into the waiting CLI.
On a remote host, the agent gives you the link and submits the code for you.

The skill also tells the agent to give you the resulting refresh token for
`COLAB_REFRESH_TOKEN` in a Codex remote environment. This reusable secret is
different from the browser code. The CLI does not read that variable directly;
the reference shows how to create its credential file from the variable.
The agent must still mediate the first login. Keep credentials out of Git.

## Sources and scope

The examples were checked against CLI 0.7.4 command help and upstream source
commit [`d4f855d`](https://github.com/googlecolab/google-colab-cli/tree/d4f855d885cf39f47af5bcae9cd7f7963c18ef09)
on 2026-10-14. The source review included all six design documents and the
[demo walkthroughs](https://github.com/googlecolab/google-colab-cli/blob/main/docs/demos.md).
Use installed command help when old design notes conflict with current options.
Authentication and paid runtime allocation were not performed during authoring.

This is an independent skill. It is not an official Google product.

## License

[Apache License 2.0](LICENSE).
