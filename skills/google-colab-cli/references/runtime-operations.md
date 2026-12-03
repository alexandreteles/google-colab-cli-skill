# Manage a Colab runtime

## Hardware and session state

| Task | Command |
| --- | --- |
| Inspect hardware and state | `colab status -s work` |
| Inspect compute-unit use | `colab usage` |
| Request a TPU | `colab new -s work --tpu v5e1` |
| Request more RAM | `colab new -s work --gpu A100 --high-mem` |
| Restart the kernel | `colab restart-kernel -s work` |
| Print the runtime browser link | `colab url -s work` |
| Export a notebook log | `colab log -s work -o history.ipynb` |

Use only the hardware the task needs. Availability depends on quota and
subscription. GPU names are T4, L4, G4, H100, and A100. TPU names are v5e1
and v6e1. Choose either a GPU or a TPU. `new` and `run` reject an unknown
accelerator name before they request a VM. High RAM requires Pro or Pro+.
L4 and TPU runtimes ignore `--high-mem`. Check the installed command help
for the available options.

The CLI stores session metadata in `~/.config/colab-cli/sessions.json`.
Use `--config PATH` to change the session metadata path. OAuth credentials
use a separate location. The backend can reclaim idle VMs. The CLI has no
keep-alive daemon. Save results promptly.

## Slow or interrupted allocation

The CLI retries the allocation POST after a read timeout or HTTP 502, 503,
or 504. It checks whether the original request succeeded before it sends
another allocation request. If the command exits with an uncertain result,
run `colab sessions` before you request another VM.

| Variable | Effect |
| --- | --- |
| `COLAB_CLI_REQUEST_TIMEOUT` | Sets the HTTP request timeout in seconds. |
| `COLAB_CLI_ASSIGN_RETRIES` | Allows up to three retries by default. Set it to `0` to disable retries. |
| `COLAB_CLI_RETRY_BACKOFF` | Sets the initial delay in seconds. The default delays are 10, 20, and 40 seconds. |

## Files, Google Cloud, and Drive

| Task | Command |
| --- | --- |
| Upload a file | `colab upload -s work data.csv /content/data.csv` |
| Download a file | `colab download -s work /content/model.bin ./model.bin` |
| List remote files | `colab ls -s work /content` |
| Delete a remote file | `colab rm -s work /content/scratch.txt` |
| Edit with the local editor | `colab edit -s work /content/config.json` |
| Authenticate Google Cloud in the VM | `colab auth -s work` |
| Mount Google Drive | `colab drivemount -s work /content/drive` |

File transfers accept individual files. Archive a directory before transfer.
`edit` uses an interactive editor.

When Drive needs consent, `drivemount` prints a URL and tries to open it in
the CLI host's browser. Give the user the full clickable link if you control
the terminal. They can open it in their own browser even on a different
computer. When they confirm access, press Enter in the same process.

`colab auth` can also request browser consent for code inside the VM. Follow
its printed prompt for the reply. Both commands allow 600 seconds for the
interactive operation.
