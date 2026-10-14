---
name: google-colab-cli
description: Use the Colab CLI to run Python scripts or notebooks on Google Colab, manage runtimes and files, and complete local or remote authentication.
---

# Google Colab CLI

## Check and install

Use Linux or macOS. On Windows, run these Bash commands in WSL. Python 3.12
or later is required by the CLI; this repository uses Python 3.14 or later.

```bash
colab version
colab --help
# If colab is not available:
uv tool install google-colab-cli
# If uv is not available, use a virtual environment:
python3 -m venv .venv
. .venv/bin/activate
python -m pip install google-colab-cli
```

In this repository, `uv sync` installs the dependency. Use `uv run colab` in
place of `colab`. Check `colab COMMAND --help` before using unfamiliar options.
Put global options before the command: `colab --auth oauth2 sessions`.

## Authenticate before allocating a runtime

```bash
colab --auth oauth2 sessions
```

OAuth2 is the current default. Use it explicitly to avoid old documentation
that lists ADC as the default. The CLI supplies a public OAuth client config.
Use `-c PATH` before the command only when a different client config is needed.

For the first login, the CLI prints a URL and waits for an authorization code.
Tell the user:

> Open this exact link in your browser: [the URL from the CLI]. Sign in with
> the Google account that has the required Colab access. Review and approve
> access. Copy the authorization code that Google displays. Paste it into the
> CLI prompt, or send it to me if I control the remote terminal.

On a remote or cloud host, keep the command running with interactive stdin.
Send the complete URL to the user. Submit their code to that same process,
then confirm that the command succeeds. The code is used once. Do not restart
the flow while the user completes it. No local browser or callback port is needed.

Credentials are saved in `~/.config/colab-cli/token.json`. In a Codex remote
environment, also give the user the refresh token so they can save it as the
environment variable `COLAB_REFRESH_TOKEN`. Explain that this is a reusable
credential, separate from the authorization code. For the exact handoff and
reuse steps, read [Remote authentication](references/remote-auth.md).
The agent must still complete the first login with the user.

Use `colab --auth adc sessions` only when valid Application Default Credentials
are already configured. For missing scopes or the wrong account, see the same
reference. `colab auth -s NAME` authenticates code **inside the VM** for Google
Cloud services; it does not log the local CLI into Colab.

## Run a script or notebook

For a single script with no files to retrieve, create and release a fresh VM:

```bash
colab run --gpu T4 --timeout 1800 train.py --epochs 3
```

Replace the file and script arguments with the user's inputs. Omit `--gpu` for
CPU. CLI options go before the script path. `run` forwards script arguments
and returns the script's exit status. It stops the VM even if execution fails.
It does not copy result files back. Use `--keep -s NAME` if results must be
downloaded later, or use an explicit session:

```bash
colab sessions
colab new -s work --gpu T4
colab install -s work -r requirements.txt
colab upload -s work data.csv /content/data.csv
colab exec -s work --timeout 1800 -f train.py
colab download -s work /content/model.bin ./model.bin
colab log -s work -o execution.md
colab stop -s work
```

Use a session name that does not conflict with an existing session. Stop only
the sessions created for this task, unless the user requests otherwise.
Retrieve required files before stopping. If a command fails, inspect the error
and complete cleanup; do not rely on a chain of successful commands for cleanup.

`exec -f` reads a **local** file and sends its code to the remote kernel.
Upload data and imported local modules separately. The local working directory
is not synchronized. `install -r` also reads a local requirements file.

```bash
printf 'print(1 + 1)\n' | colab exec -s work
colab exec -s work --timeout 600 -f analysis.ipynb
colab exec -s work --output-image plot.png -f plot.py
colab exec -s work --env MODE=preview -f analysis.py
```

A notebook produces a local `analysis_output.ipynb`. `--output-image` saves
an image locally. `--env KEY=VALUE` sets a remote kernel variable and can be
repeated on `exec` or `run`. Do not pass the CLI refresh token to the VM.
The default execution timeout is 30 seconds. Increase it for long jobs.
Read errors in the output as well as the exit status, especially with `exec`.

## Other tasks

| Task | Example |
| --- | --- |
| Inspect hardware and state | `colab status -s work` |
| Inspect compute-unit use | `colab usage` |
| Request a TPU | `colab new -s work --tpu v5e1` |
| Request more RAM | `colab new -s work --gpu A100 --high-mem` |
| List remote files | `colab ls -s work /content` |
| Delete a remote file | `colab rm -s work /content/scratch.txt` |
| Edit with the local editor | `colab edit -s work /content/config.json` |
| Restart the kernel | `colab restart-kernel -s work` |
| Print the runtime browser link | `colab url -s work` |
| Authenticate Google Cloud in the VM | `colab auth -s work` |
| Mount Google Drive | `colab drivemount -s work /content/drive` |
| Export a notebook log | `colab log -s work -o history.ipynb` |
| Run a remote shell command | `printf 'df -h /content\n' \| colab console -s work` |
| Open an SSH shell | `colab ssh -s work -i ~/.ssh/id_ed25519` |

Use only the hardware needed for the task. Availability depends on quota and
subscription. Current GPU names are T4, L4, G4, H100, and A100; TPU names are
v5e1 and v6e1. Choose either GPU or TPU. High RAM requires Pro or Pro+ and is
ignored for L4 and TPUs. Check help for changes in the installed version.

File transfers accept individual files. Archive a directory before transfer.
Drive and VM authentication can require another browser consent step; forward
the printed URL and return the requested code or Enter key to the same process.
They have a 600-second timeout. `repl`, `console`, and `edit` are interactive;
prefer `exec` for automation. Piped `repl` and `console` input exits on EOF,
but console output can contain terminal control characters.

SSH requires OpenSSH and an Ed25519 or ECDSA key; RSA is not accepted. It can
create a VM when no matching session exists. `ssh --rm` removes only an
auto-created VM in interactive mode. `ssh --proxy-mode --rm` removes the bridged
session on disconnect. Check `colab ssh --help` before using it for an IDE.

Session metadata is in `~/.config/colab-cli/sessions.json`; `--config PATH`
changes that path, not the OAuth token path. The backend can reclaim idle VMs.
The CLI has no keep-alive daemon. Save results promptly.

For details, use the [upstream docs](https://github.com/googlecolab/google-colab-cli/tree/main/docs)
and the installed command help. Some design docs describe old or planned behavior.
