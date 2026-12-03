# Supply a refresh token in Codex Cloud

Use these settings when the user has selected Codex Cloud and wants to reuse
a Colab login.

## Current cloud environments

1. Configure the environment to request a personal environment variable named
   `COLAB_REFRESH_TOKEN`.
2. Ask the user to open **Settings > Codex Cloud > Personal vault** and select
   **Add**. Choose **Environment variable**, enter the key and value, and
   select the target environment under **Applies to**.
3. Run the import in the user's task. The helper needs the actual value in its
   environment. A network secret supplies a placeholder to the process.

Give the user the settings instructions as a clickable link.
[Cloud environments and Personal vault](https://learn.chatgpt.com/docs/environments/cloud-environments#configure-environment-variables-and-network-secrets)

## Legacy cloud environments

A legacy **Secret** is available during setup. Install the CLI and run the
import during setup if the user has private storage for the resulting
credential. For an ADC file, set `GOOGLE_APPLICATION_CREDENTIALS` to its
absolute path in the environment settings so later task processes can find
it. A setup-shell `export` applies only to that shell. Keep personal
credentials out of shared setup caches.
[Legacy cloud environment settings](https://learn.chatgpt.com/docs/environments/cloud-environment#environment-variables-and-secrets)

Use the import commands for the selected credential store.
[Credential reuse](remote-auth.md)
