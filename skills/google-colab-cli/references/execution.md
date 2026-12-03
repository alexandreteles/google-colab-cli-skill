# Run a script or notebook

## Run one script

Use `colab run` for a single script with no files to retrieve.

```bash
colab run --gpu T4 --timeout 1800 train.py --epochs 3
```

Replace the file and script arguments with the user's inputs. Omit `--gpu`
for a CPU. Put CLI options before the script path. Put script arguments after
the path. `run` forwards these arguments and returns the script's exit status.
To download result files, use `--keep -s NAME` or use a named session.

By default, `run` tries to release the VM even if the script fails. In 0.8.0,
it can print `Session terminated.` after a failed release. If cleanup is
uncertain, run `colab sessions` and check whether the task's endpoint is still
active. The CLI can list it under `[?]` if it removed the local name.

## Work in a named session

This example runs a script and downloads a model. Choose an unused session
name and use it for each command.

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

`exec -f` reads a local file and sends its code to the remote kernel.
Upload data and imported local modules separately. `install -r` also reads a
local requirements file. If a command fails, inspect the error, retrieve the
required files, and complete cleanup.

## Notebook, image, and standard input examples

These examples use an active session named `work`.

```bash
printf 'print(1 + 1)\n' | colab exec -s work
colab exec -s work --timeout 600 -f analysis.ipynb
colab exec -s work --output-image plot.png -f plot.py
colab exec -s work --env MODE=preview -f analysis.py
```

The notebook example writes `analysis_output.ipynb` locally. `--output-image`
saves an image locally. Repeat `--env KEY=VALUE` on `exec` or `run` to set
remote kernel environment variables. Keep the CLI refresh token on the local
host. Check the output for errors as well as the exit status, especially with
`exec`.

For `run` and `exec`, `--timeout` sets how long the CLI waits between messages
from the kernel. The default is 30 seconds. A job can run longer while it
produces output. Increase the timeout for a job with long periods of silence.
Use `--timeout 0` to disable the idle limit.
