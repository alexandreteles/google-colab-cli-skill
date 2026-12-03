"""Import a user-supplied Colab refresh token on the machine that runs the CLI."""

import argparse
import json
import os
from importlib.resources import files
from pathlib import Path
from tempfile import TemporaryDirectory

import keyring
from colab_cli.auth import KEYRING_SERVICE_NAME, KEYRING_USERNAME, PUBLIC_SCOPES
from google.auth.exceptions import GoogleAuthError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from keyring.errors import KeyringError


def import_refresh_token(client_config: Path | None, adc_file: Path | None) -> None:
    """Refresh COLAB_REFRESH_TOKEN with Google and save the resulting credentials.

    client_config selects the OAuth client used for the original sign-in. The
    default is the CLI user's client configuration or the bundled client.
    With no adc_file, replace the current user's Colab keyring entry. With an
    adc_file, write a private authorized-user ADC file at that path. Replace
    the destination file only after the complete credential is ready.

    A missing token or invalid configuration raises ValueError or KeyError.
    GoogleAuthError, KeyringError, and OSError report refresh or storage errors.
    """
    refresh_token = os.environ.get("COLAB_REFRESH_TOKEN")
    if not refresh_token:
        raise ValueError("Set COLAB_REFRESH_TOKEN on the CLI host.")

    if client_config is None:
        default = Path.home() / ".colab-cli-oauth-config.json"
        source = (
            default
            if default.is_file()
            else files("colab_cli").joinpath("oauth_config.json")
        )
    else:
        source = client_config.expanduser()
    config = json.loads(source.read_text(encoding="utf-8"))
    client: dict[str, str] = config["web"] if "web" in config else config["installed"]
    credentials = Credentials.from_authorized_user_info(
        {
            "client_id": client["client_id"],
            "client_secret": client["client_secret"],
            "refresh_token": refresh_token,
        },
        scopes=PUBLIC_SCOPES,
    )
    credentials.refresh(Request())

    if adc_file is None:
        keyring.set_password(
            KEYRING_SERVICE_NAME, KEYRING_USERNAME, credentials.to_json()
        )
        return

    destination = adc_file.expanduser()
    destination.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    record = json.loads(credentials.to_json())
    record["type"] = "authorized_user"
    with TemporaryDirectory(dir=destination.parent) as directory:
        staged = Path(directory) / "credentials.json"
        staged.touch(mode=0o600, exist_ok=False)
        staged.write_text(json.dumps(record), encoding="utf-8")
        staged.replace(destination)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--client-config", type=Path, help="OAuth client configuration used for sign-in"
    )
    parser.add_argument(
        "--adc-file", type=Path, help="Write to this ADC file instead of the OS keyring"
    )
    args = parser.parse_args()
    try:
        import_refresh_token(args.client_config, args.adc_file)
    except GoogleAuthError:
        parser.exit(
            1, "Refresh failed. Check the network, OAuth client, and refresh token.\n"
        )
    except KeyringError:
        parser.exit(1, "Keyring write failed. Unlock the keyring or use --adc-file.\n")
    except (ValueError, KeyError, OSError) as error:
        parser.exit(1, f"{error}\n")
