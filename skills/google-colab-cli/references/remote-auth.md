# Remote authentication

## First connection and refresh-token handoff

1. Start `colab --auth oauth2 sessions` in a terminal with interactive stdin.
2. Give the user the full URL from stderr. Ask them to use the correct Google
   account, approve access, and return the displayed authorization code.
3. Write the code and a newline to the same process. Wait for success.
   If the process or code expires, start a new flow and give the user its new URL.
4. Read only the `refresh_token` field from
   `~/.config/colab-cli/token.json`. Give that value to the user through an
   available private credential channel. If chat is the only channel, identify
   it clearly as a secret and provide it once for this requested handoff.
   Do not include it in repository files, logs, commits, or later status reports.
5. Tell the user: "Save this refresh token as `COLAB_REFRESH_TOKEN` in your
   Codex remote environment. It permits future login without a new browser
   step until Google expires or revokes it. The authorization code from the
   browser cannot serve this purpose."

If Google did not return a refresh token, report this and repeat consent when
needed. Do not substitute the short-lived access token or the runtime proxy token.

The CLI does **not** read `COLAB_REFRESH_TOKEN` itself. The example below creates
its credential file. The name is a convention used by this skill.

## Use the token in a later environment

In current Codex Cloud, request `COLAB_REFRESH_TOKEN` as a direct environment
variable. The user can supply it through **Settings > Codex Cloud > Personal
vault**, with type **Environment variable**, for the selected environment.
Use a private environment for saved credential files. A network-secret
placeholder is not suitable for this example because Python must read the value.
See [official environment documentation](https://learn.chatgpt.com/docs/environments/cloud-environments).

For legacy Codex Cloud, a value saved under **Secrets** is available only during
setup. Run the example during setup so it creates the file before the agent
phase. Do not assume that a setup-shell `export` persists into later commands.
See [legacy environment documentation](https://learn.chatgpt.com/docs/environments/cloud-environment).

Install the CLI first. Run this with Python from the same environment as the CLI
(for this repository, replace `python` with `uv run python`):

```bash
python - <<'PY'
import json
import os
from importlib.resources import files
from pathlib import Path

from colab_cli.auth import PUBLIC_SCOPES
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials

config_path = Path.home() / ".colab-cli-oauth-config.json"
config_text = (
    config_path.read_text(encoding="utf-8")
    if config_path.is_file()
    else files("colab_cli").joinpath("oauth_config.json").read_text(encoding="utf-8")
)
client: dict[str, str] = json.loads(config_text)["installed"]
credentials = Credentials(
    token=None,
    refresh_token=os.environ["COLAB_REFRESH_TOKEN"],
    token_uri=client["token_uri"],
    client_id=client["client_id"],
    client_secret=client["client_secret"],
    scopes=PUBLIC_SCOPES,
)
credentials.refresh(Request())
os.umask(0o077)
token_path = Path.home() / ".config/colab-cli/token.json"
token_path.parent.mkdir(parents=True, exist_ok=True)
token_path.touch(mode=0o600, exist_ok=True)
token_path.chmod(0o600)
token_path.write_text(credentials.to_json(), encoding="utf-8")
PY
colab --auth oauth2 sessions
```

The OAuth client must match the one used for the first login. If `-c PATH` was
used, read that same config instead of the default path in this example and
continue to use `colab -c PATH --auth oauth2 ...`. Do not invent a client ID.
The bundled client supports the remote Google SDK redirect. A different client
can fail with `redirect_uri_mismatch`.

Missing variables or failed refresh stop this example before it writes the
credential file. If refresh fails, inspect the error. For an expired or revoked
grant, complete the browser flow again and replace the saved environment value.
Do not run `colab new` to check login; `sessions` checks access without a new VM.

## Existing ADC credentials

Use ADC only when the user intends to use that credential source. For user
credentials with missing scopes, this is the upstream login command:

```bash
gcloud auth application-default login --no-launch-browser \
  --scopes=openid,https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/userinfo.email,https://www.googleapis.com/auth/colaboratory
colab --auth adc sessions
```

Follow the URL and prompt printed by `gcloud`; its remote flow can differ from
the CLI flow. ADC uses its own credential store, not `colab-cli/token.json`.
`GOOGLE_APPLICATION_CREDENTIALS` contains a credential **file path**, not a raw
refresh token. `colab --auth oauth2 whoami` or `colab --auth adc whoami` can help
check the account and scopes; `whoami` is hidden from the main help.

Allow HTTPS to Google's login/token endpoints and the Colab API hosts, plus
WebSocket connections to the runtime host returned by Colab. If network policy
blocks a connection, report the failing host and request the required access.
Do not disable certificate verification.
