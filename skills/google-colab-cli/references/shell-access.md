# Use a shell or an interactive Python prompt

## Run one shell command

Use SSH to run a command on an existing session. The CLI returns the remote
command's exit status. This form does not allocate a VM.

```bash
colab ssh -s work -- df -h /content
```

Pass arguments as separate words after `--`. A single quoted command string
is a remote shell command line.

If SSH is unavailable, send a fixed shell command to the IPython kernel.
The shell exit status does not propagate through this form of `exec`.

```bash
printf '%s\n' '!df -h /content' | colab exec -s work
```

Use `%%bash` on the first line for a fixed multiline shell script. IPython
expands expressions in `!` lines. Pass user-supplied arguments separately
through SSH.

## Interactive access

For a Python prompt, use `colab repl -s work`. Piped input ends at EOF.
For Python automation, see [Scripts and notebooks](execution.md).

For an SSH shell, use OpenSSH with an Ed25519 or ECDSA key. The `-i` option
accepts the private key path or its `.pub` path.

```bash
colab ssh -s work -i ~/.ssh/id_ed25519
```

Bare `colab ssh` can create a VM if there are no saved sessions. In
interactive mode, `--rm` removes only a VM that SSH created. In proxy mode,
`-s NAME` can create a missing session, and `--rm` removes the bridged session
on disconnect. Check `colab ssh --help` before you use SSH with an IDE.
