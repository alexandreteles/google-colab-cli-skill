# Reuse a Colab refresh token on another host

Use this procedure when the user wants another CLI host to reuse an existing
login. On a host with a saved login, start with the OS keyring or configured
ADC. For the first browser login, see [Authentication](authentication.md).

## Supply the refresh token

On the source host, have the user open their OS credential manager. The Colab
entry uses service `google-colab-cli` and account `oauth_token`. Copy only the
`refresh_token` field from its JSON record into the destination's private
input. If you control the source terminal, use the user's chosen private
credential channel for the transfer. Keep the reusable token out of chat,
logs, and repository files. A browser authorization code works only once.

If the source keyring has no refresh token, complete browser consent on a host
with a working keyring or set up ADC on the destination. Check that the user
wants to reuse this Google account before replacing a destination login.

The import example reads `COLAB_REFRESH_TOKEN`. This variable belongs to the
skill. The Colab CLI reads the saved credential on later calls.

- **Local terminal.** Have the user enter the value at a hidden Bash prompt
  on the destination. Run the import from that same shell.

  ```bash
  read -r -s -p 'Colab refresh token: ' COLAB_REFRESH_TOKEN
  printf '\n'
  export COLAB_REFRESH_TOKEN
  ```

- **Remote host or CI.** Ask the user to set a private environment variable
  named `COLAB_REFRESH_TOKEN` for the process that runs the import. For an
  interactive SSH session, the same Bash prompt works in the remote shell.
- **Codex Cloud.** If the user selected Codex Cloud, follow the settings for
  their environment. [Codex Cloud settings](codex-cloud.md)

## Import on the destination

Run the commands below from the installed skill directory. Use the Python
interpreter that has the CLI package. [Import helper](../scripts/import_refresh_token.py)

- In this repository, use `uv run python` and `uv run colab` from `skills/google-colab-cli`.
- For a standalone `uv tool install`, use `"$(uv tool dir)/google-colab-cli/bin/python"` in place of `python`.
- For a Python virtual environment, activate it first.

If the original login used `-c PATH`, pass the same client configuration to
the helper with `--client-config PATH`. Continue to use `-c PATH` for that
client with the OAuth2 provider.

**With an unlocked OS keyring**, import the token into the current OS user's
Colab entry. This replaces that entry. If the user wants to keep a different
account in the keyring, choose a separate ADC file below.

```bash
python scripts/import_refresh_token.py && colab --auth oauth2 sessions
```

**Without a usable keyring**, choose a private ADC file outside the repository.
The helper replaces the file at the path you select. It refreshes the
credential with Google before saving it. This example checks access after a
successful import.

```bash
colab_adc_file="$HOME/.config/colab-cli/skill-adc.json"
python scripts/import_refresh_token.py --adc-file "$colab_adc_file" &&
  export GOOGLE_APPLICATION_CREDENTIALS="$colab_adc_file" &&
  colab --auth adc sessions
```

For later ADC commands, set `GOOGLE_APPLICATION_CREDENTIALS` to the same path
in the shell or service that runs `colab`. Keep `--auth adc` before the
command. After a successful import, you can run `unset COLAB_REFRESH_TOKEN`
in the interactive shell. If Google rejects the refresh, check the OAuth
client. For an expired or revoked grant, repeat browser consent.
