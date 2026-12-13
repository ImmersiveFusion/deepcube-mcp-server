# Connect an MCP client to the DeepCube MCP Server

Register `dcp` with the MCP client you use. Every client needs the same three things:

- the **full path** to the `dcp` binary (`dcp.exe` on Windows);
- the environment variable `IF_ApiKey`, set to your DeepCube API key;
- optionally `IF_BaseUrl`, if you use a DeepCube API other than the default
  (see the [reference](../reference.md#configuration)).

The server takes no arguments and speaks MCP over stdio.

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

This form stores the key in the file, so keep that file private.

## If the server does not connect

Restart the client after any config change. If it still fails, run `dcp` in a terminal
with the same `IF_ApiKey` and read the message it writes to standard error; the
[startup errors](../reference.md#startup-errors) table says what each one means.
