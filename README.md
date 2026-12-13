# DeepCube™ MCP Server

The DeepCube MCP Server lets an AI assistant in your editor or terminal read the
telemetry in your DeepCube grid: system health, errors, traces, logs and charts. It is a
Model Context Protocol (MCP) server for clients such as VS Code with GitHub Copilot,
Claude Code, Claude Desktop and Cursor. Reach for it when you want to ask "is everything
ok?" or "show me the stack trace" without leaving the place you write code. Every tool
reads and none changes anything, so to configure or change your grid, use DeepCube
itself.

## Quick start

### Prerequisites

- A **DeepCube API key** for the grid you want to read. Your grids and their keys are in
  the [DeepCube portal](https://portal.deepcube.ai); if you do not have a grid yet, start
  with [Getting Started](https://docs.deepcube.ai/Getting-Started).
- An **MCP client**: VS Code with GitHub Copilot, Claude Code, Claude Desktop, Cursor,
  or any client that runs MCP servers over stdio.

Nothing else. The server is a single self-contained executable, `dcp`; you do not need
the .NET runtime.

Anyone holding your API key can read that grid's telemetry. Keep it out of source
control and out of anything you share.

### 1. Download `dcp`

From the [latest release](https://github.com/ImmersiveFusion/deepcube-mcp-server/releases/latest),
download the archive for your platform:

| Platform | Archive |
|---|---|
| Windows (Intel/AMD) | `dcp-windows-amd64.zip` |
| Windows (ARM) | `dcp-windows-arm64.zip` |
| Linux (Intel/AMD) | `dcp-linux-amd64.zip` |
| Linux (ARM) | `dcp-linux-arm64.zip` |
| macOS (Apple silicon) | `dcp-darwin-arm64.zip` |
| macOS (Intel) | `dcp-darwin-amd64.zip` |

### 2. Unzip it somewhere stable

Your MCP client will point at the binary's full path, so do not leave it in Downloads.

Windows (PowerShell), from the folder you downloaded to:

```powershell
Expand-Archive dcp-windows-amd64.zip -DestinationPath "$env:LOCALAPPDATA\Programs\dcp"
```

The binary is now `%LOCALAPPDATA%\Programs\dcp\dcp.exe`.

macOS and Linux, replacing `<platform>` with the one you downloaded:

```bash
unzip dcp-<platform>.zip -d ~/.local/share/dcp
chmod +x ~/.local/share/dcp/dcp
```

The binary is now `~/.local/share/dcp/dcp`. On macOS the binary is not notarized, so
clear the quarantine flag once or Gatekeeper blocks the first run:

```bash
xattr -d com.apple.quarantine ~/.local/share/dcp/dcp
```

### 3. Check that your key works

Run the binary once by hand with your key. Windows (PowerShell):

```powershell
$env:IF_ApiKey = "<your-api-key>"
& "$env:LOCALAPPDATA\Programs\dcp\dcp.exe"
```

macOS and Linux:

```bash
IF_ApiKey="<your-api-key>" ~/.local/share/dcp/dcp
```

If the key is good, `dcp` keeps running: it is waiting for an MCP client on standard
input. Press Ctrl+C to stop it. If it exits instead, it printed the reason; for
example `API Key was not provided` means the variable was not set. The
[startup errors](docs/reference.md#startup-errors) table lists the others.

### 4. Register it with your MCP client

Add this to your client's MCP configuration, using the full path from step 2 (see the
example below). Restart the client, then ask your assistant:

```text
Is everything ok?
```

It should call `GetSystemHealth` and answer with the state of each service in your grid.

## Example: an MCP client configuration

Claude Desktop, Cursor and other clients that read an `mcpServers` block take this as it
is, with the two placeholders replaced:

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

On Windows, write the path with doubled backslashes, for example
`"C:\\Users\\<you>\\AppData\\Local\\Programs\\dcp\\dcp.exe"`.

VS Code uses a `servers` block and can prompt for the key instead of storing it in the
file, and Claude Code registers servers from the command line. Both are in
[Connect an MCP client](docs/how-to/connect-an-mcp-client.md).

Once connected, try prompts such as:

```text
Were there any errors yesterday?
Show me SQL errors in the last hour
Show me the stack trace
```

## Documentation

| Page | Read it when |
|---|---|
| [Connect an MCP client](docs/how-to/connect-an-mcp-client.md) | You use VS Code, Claude Code, Claude Desktop or Cursor and want the exact config |
| [Reference](docs/reference.md) | You need the environment variables, the release archives, a startup error, or the full list of tools |
| [CONTRIBUTING.md](CONTRIBUTING.md) | You want to build, test or change the server |
| [CHANGELOG.md](CHANGELOG.md) | You want to know what changed between releases |
| [docs.deepcube.ai](https://docs.deepcube.ai) | You want the DeepCube product documentation |

## How it fits with DeepCube

The server is a client of the DeepCube API: it reads the telemetry your services already
send to a DeepCube grid, and exposes the same tools as the assistant in the DeepCube
client.

## Contributing

Bug reports and pull requests are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md),
or [open an issue](https://github.com/ImmersiveFusion/deepcube-mcp-server/issues).

To report a security problem, do not open an issue; follow the
[security policy](https://github.com/ImmersiveFusion/.github/blob/main/SECURITY.md).

## Contact

Questions or support: [Discord](https://discord.gg/DKhCup3yDQ), or learn more at
[deepcube.ai](https://deepcube.ai).

## License

MIT, see [LICENSE](LICENSE).
