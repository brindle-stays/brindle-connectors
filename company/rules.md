# What each rule does, and who can still get around it

The file: `managed-settings.json`. It has no comments inside: Claude Code reads strict JSON and doesn't start with a
broken company file.

| System | Place | Install, remove |
|---|---|---|
| Linux, WSL | `/etc/claude-code/` | `sudo python3 company/install.py`, with `--remove` |
| macOS | `/Library/Application Support/ClaudeCode/` | the same |
| Windows | `C:\Program Files\ClaudeCode\` | `python company\install.py` in a terminal started as administrator |

More files can lie beside it in `managed-settings.d/`; they are added in the order of their names.

| Rule | What it does | The test | What it doesn't stop |
|---|---|---|---|
| `permissions.deny` | These commands and files are refused in every mode | Ask for `curl` | Another program that does the same, such as `python -c "import urllib.request ..."`. For that you need a network rule or the sandbox |
| `disableBypassPermissionsMode` | `--dangerously-skip-permissions` has no effect | Start with the flag and ask for a new file | Auto mode is still there: it is another key |
| `allowedMcpServers` with `serverUrl` | A tool server is allowed by its address | Same name, wrong address | A server at the right address that has changed. A list with `serverName` only would let the wrong address in |
| `allowManagedMcpServersOnly` | Only the company's list counts, developers can't add to it | The same test | Tools that aren't tool servers |
| `env` with the telemetry | The measurements go to the company | A developer sets another address | Other coding tools, which send nothing |
| `traffic/20-traffic.json` | All model traffic goes through the company's gateway | A developer sets another address | A network that lets everything out |

**Who can always get around it:** an administrator of the computer, and anybody who uses another program. The file is a
rule for one tool and no wall. The wall is the network, the rights in GitHub and the key.

**Rules from the console** (Team and Enterprise plans) need no file on the computer. They reach a developer only
after the sign-in with the company's account, and not one who uses Amazon Bedrock, Google Cloud, Microsoft Foundry or an own
address. A file on the computer reaches them all. If both exist, by default only the highest place counts:
the console first, then the device management, then this file. `managedSourcesBehavior: "merge"` in the
highest one adds them up.
