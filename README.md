# DeepCube™ MCP Server

This version connects to the DeepCube API with a grid API key. An update for personal access tokens is in progress.

The DeepCube MCP Server lets an AI assistant in your editor or terminal read the
telemetry in your DeepCube grid: system health, errors, traces, logs and charts. It is a
Model Context Protocol (MCP) server for clients such as VS Code with GitHub Copilot,
Claude Code, Claude Desktop and Cursor. Reach for it when you want to ask "is everything
ok?" or "show me the stack trace" without leaving the place you write code. Every tool
reads and none changes anything, so to configure or change your grid, use DeepCube
itself.

## Quick start

This path uses Claude Code on macOS or Linux. For VS Code, Claude Desktop, Cursor or
Windows, follow [Connect an MCP client](docs/how-to/connect-an-mcp-client.md) instead.

### Prerequisites

- A **DeepCube API key** for the grid you want to read. Your grids and their keys are in
  the [DeepCube portal](https://portal.deepcube.ai); if you do not have a grid yet, start
  with [Getting Started](https://docs.deepcube.ai/Getting-Started).
- **Claude Code**, with the `claude` command on your path.
- `curl` and `unzip`.

You do not need .NET: the server is a single self-contained executable, `dcp`.

Anyone holding your API key can read that grid's telemetry. Keep it out of source
control and out of anything you share.

### 1. Download and unzip `dcp`

Replace `<platform>` with `darwin-arm64` (Apple silicon), `darwin-amd64` (Intel Mac),
`linux-amd64` or `linux-arm64`:

```bash
curl -fsSLO https://github.com/ImmersiveFusion/deepcube-mcp-server/releases/latest/download/dcp-<platform>.zip
unzip -o dcp-<platform>.zip -d ~/.local/share/dcp
chmod +x ~/.local/share/dcp/dcp
```

Check with `ls ~/.local/share/dcp`: you should see `dcp`, `LICENSE` and `README.md`.

### 2. Check that your key works

```bash
IF_ApiKey="<your-api-key>" ~/.local/share/dcp/dcp
```

If the key is good, `dcp` keeps running: it is waiting for an MCP client to talk to it.
Press Ctrl+C to stop it. If it exits instead, it printed the reason; for example
`API Key was not provided` means the variable was not set. The
[startup errors](docs/reference.md#startup-errors) table lists the others.

### 3. Register it with Claude Code

```bash
claude mcp add --scope local deepcube -e IF_ApiKey="<your-api-key>" -- ~/.local/share/dcp/dcp
claude mcp list
```

`claude mcp list` should show `deepcube` as connected.

### 4. Ask a question

Start Claude Code and ask:

```text
Is everything ok?
```

It should call `GetSystemHealth` and answer with the state of each service in your grid.

## Example: install and register in one paste

The same steps as one block, for macOS or Linux. Replace the two placeholders:

```bash
PLATFORM=<platform>   # darwin-arm64, darwin-amd64, linux-amd64 or linux-arm64
curl -fsSLO "https://github.com/ImmersiveFusion/deepcube-mcp-server/releases/latest/download/dcp-$PLATFORM.zip"
unzip -o "dcp-$PLATFORM.zip" -d ~/.local/share/dcp
chmod +x ~/.local/share/dcp/dcp
claude mcp add --scope local deepcube -e IF_ApiKey="<your-api-key>" -- ~/.local/share/dcp/dcp
claude mcp list
```

Once connected, try prompts such as:

```text
Were there any errors yesterday?
Show me SQL errors in the last hour
Show me the stack trace
```

## Documentation

| Page | Read it when |
|---|---|
| [Connect an MCP client](docs/how-to/connect-an-mcp-client.md) | You use VS Code, Claude Desktop, Cursor or another client, or you are on Windows |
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
