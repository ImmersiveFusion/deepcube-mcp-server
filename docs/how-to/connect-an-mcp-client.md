# Connect an MCP client to the DeepCube MCP Server

Install `dcp` and register it with the MCP client you use. The README's
[quick start](../README.md#quick-start) covers Claude Code on macOS and Linux; this page
covers the other clients and Windows.

## Get `dcp`

Download the archive for your platform from the
[latest release](https://github.com/ImmersiveFusion/deepcube-mcp-server/releases/latest).
The archive names are listed in the [reference](../reference.md#release-archives). Unzip
it somewhere stable, because your client points at the binary's full path.

Windows (PowerShell), from the folder you downloaded to:

```powershell
Expand-Archive dcp-windows-amd64.zip -DestinationPath "$env:LOCALAPPDATA\Programs\dcp"
Test-Path "$env:LOCALAPPDATA\Programs\dcp\dcp.exe"
```

`Test-Path` should print `True`. To check your key, run it once by hand:

```powershell
$env:IF_ApiKey = "<your-api-key>"
& "$env:LOCALAPPDATA\Programs\dcp\dcp.exe"
```

If the key is good it keeps running, waiting for a client; press Ctrl+C. If it exits,
it printed the reason (see [startup errors](../reference.md#startup-errors)).

macOS and Linux:

```bash
unzip -o dcp-<platform>.zip -d ~/.local/share/dcp
chmod +x ~/.local/share/dcp/dcp
```

On macOS, if you downloaded with a browser, Gatekeeper blocks the first run because the
binary is not notarized. Clear the quarantine flag once:

```bash
xattr -d com.apple.quarantine ~/.local/share/dcp/dcp
```

## What every client needs

- the **full path** to the `dcp` binary (`dcp.exe` on Windows);
- the environment variable `IF_ApiKey`, set to your DeepCube API key;
- optionally `IF_BaseUrl` (see the [reference](../reference.md#configuration)).

The server takes no arguments. Clients start it as a local program and talk to it over
standard input and output (the MCP "stdio" transport).

Your API key lets anyone who holds it read that grid's telemetry. Keep it out of source
control and out of any config file you share. Where a client can prompt for the key and
keep it in its own secret storage, use that.

## VS Code with GitHub Copilot

Add `.vscode/mcp.json` to your workspace. This form prompts for the key and keeps it in
VS Code's secret storage rather than in the file:

```json
{
  "inputs": [
    {
      "type": "promptString",
      "id": "if-key",
      "description": "DeepCube API Key",
      "password": true
    }
  ],
  "servers": {
    "deepcube": {
      "type": "stdio",
      "command": "<full-path-to-dcp>",
      "env": {
        "IF_ApiKey": "${input:if-key}"
      }
    }
  }
}
```

On Windows, escape the backslashes in the path, for example
`C:\\Users\\<you>\\AppData\\Local\\Programs\\dcp\\dcp.exe`. In Copilot Chat, switch to
Agent mode to use the tools.

## Claude Code

```bash
claude mcp add --scope local deepcube -e IF_ApiKey="<your-api-key>" -- "<full-path-to-dcp>"
```

Check it with `claude mcp list`: the `deepcube` entry should show as connected.

## Claude Desktop, Cursor and other clients

Clients that use an `mcpServers` block take this shape in their own config file:

```json
{
  "mcpServers": {
    "deepcube": {
      "command": "<full-path-to-dcp>",
      "env": { "IF_ApiKey": "<your-api-key>" }
    }
  }
}
```

This form stores the key in the file, so keep that file private. On Windows, write the
path with doubled backslashes.

## If the server does not connect

Restart the client after any config change. If it still fails, run `dcp` in a terminal
with the same `IF_ApiKey` and read the message it writes to standard error; the
[startup errors](../reference.md#startup-errors) table says what each one means.
