---
name: google-colab-cli
description: Use the Colab CLI to run Python scripts or notebooks on Google Colab, manage runtimes and files, and complete local or remote authentication.
---

# Google Colab CLI

Use `uv run colab` in this repository. Use `colab` for a standalone install.
Put global options before the command. If a command fails or this skill does
not cover the task, check the latest upstream documentation. Use `colab version`
and `colab COMMAND --help` to confirm which options your installation supports.
[Google Colab CLI documentation](https://github.com/googlecolab/google-colab-cli/tree/main/docs)

For sign-in or credential setup, use the CLI location the user specified. If
the location is unclear, ask whether the CLI runs on their computer, on a
remote host, or in Codex Cloud. When you control the terminal, give the user
the clickable link printed by the CLI and keep the process open for their reply.

Before you allocate a runtime, check access with `colab --auth oauth2 sessions`
or `colab --auth adc sessions` for configured Application Default Credentials
(ADC). Use the same provider for later commands. Choose an unused session name.
Download required files before you stop the session. Complete cleanup even
if a command fails. Stop only sessions created for this task unless the user
asks you to stop others.

## Task references

- Install or locate the CLI. [Installation](references/installation.md)
- Sign in from any CLI host, check the account, or set up ADC. [Authentication](references/authentication.md)
- Reuse a refresh token on another CLI host. [Credential reuse](references/remote-auth.md)
- Run a script once, execute a notebook, or download results from a named session. [Scripts and notebooks](references/execution.md)
- Choose hardware, check usage, manage files, mount Drive, or export logs. [Runtime operations](references/runtime-operations.md)
- Use a remote shell, a Python prompt, or SSH with an IDE. Interactive SSH can create a VM. [Shell access](references/shell-access.md)
