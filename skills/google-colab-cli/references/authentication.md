# Authenticate before you allocate a runtime

## Browser sign-in

1. Use the host the user selected. Start `colab --auth oauth2 sessions` in a
   terminal that accepts input. OAuth2 is the default. If the command lists
   sessions, including an empty list, the CLI already has access.
2. For a new login, keep the command running. Give the user the full URL from
   the CLI as a clickable link. Keep all query parameters. Ask them to open
   the link, select the Google account with Colab access, and review the
   consent request. Their browser can be on a different computer.
3. Google displays a one-time authorization code. If the user controls the
   terminal, ask them to paste it at the waiting prompt. If you control the
   terminal, ask them to return only that code. Use private input when
   available. Enter the code and a newline in the same process.
4. Wait for the session list. If the code or process expired, start a new
   login and give the user the new link.

The CLI supplies an OAuth client configuration. If the user needs a different
client, put `-c PATH` before the command. The client must support Google's
remote authorization redirect.

## Save the login on this host

The CLI saves OAuth credentials in the user's OS keyring. Later commands
under that OS account can reuse the login. On upgrade, the CLI can import
`~/.config/colab-cli/token.json` into the keyring. It removes the old file
after a successful import or when it finds an existing keyring credential.

If the CLI reports a keyring error, the next command can prompt again. Offer
to use an unlocked keyring or configured ADC. If the user wants to transfer a
login to another host, see [Credential reuse](remote-auth.md).

## Application Default Credentials

Use `colab --auth adc sessions` to check existing ADC. Keep `--auth adc`
before each later Colab command. If the user has a credential file, ask them
to set its path in the terminal or job that runs the CLI. In Bash, replace
the example path with the actual path on that host.

```bash
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
colab --auth adc sessions
```

For a host without a usable keyring, the user can also sign in with
`gcloud`. Run the following command on the CLI host to grant the scopes that
Colab needs. If you run `gcloud`, keep it open, give the user its clickable
link, and enter the reply that its prompt requests.

```bash
gcloud auth application-default login --no-launch-browser \
  --scopes=openid,https://www.googleapis.com/auth/cloud-platform,https://www.googleapis.com/auth/userinfo.email,https://www.googleapis.com/auth/colaboratory
```

After sign-in, check access with `colab --auth adc sessions`. An existing
`GOOGLE_APPLICATION_CREDENTIALS` setting takes precedence over the
`gcloud` login. To check the account and scopes, run `colab --auth adc whoami`
or `colab --auth oauth2 whoami` for the selected provider.

`colab auth -s NAME` gives code inside an existing VM access to Google Cloud
services. For a connection error, check HTTPS access to Google's login and
Colab API hosts. Runtime connections also need WebSocket access. If a network
policy blocks a required host, report the host and request access. Keep
certificate checks enabled.
