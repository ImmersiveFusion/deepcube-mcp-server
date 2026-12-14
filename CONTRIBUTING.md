# Contributing to the DeepCube MCP Server

Thanks for looking. The DeepCube MCP Server is a small Model Context Protocol server,
`dcp`, that lets an AI assistant read the telemetry in a DeepCube grid. Bug reports,
code and docs are all welcome.

## The one thing to keep in mind

**Every tool reads, and the tool set matches the assistant in the DeepCube client.**
The tools share their names and their input checks with that assistant, so a prompt
written for one works with the other. `tests/IF.APM.App.MCP.Server.UnitTests/Tools/ApmToolParityTests.cs`
and `ToolSurfaceTests.cs` hold that line.

So a tool that writes to a grid, or a tool whose name or behaviour drifts from the
assistant's, is going the wrong way. If you want either, open an issue first and let us
talk about it before you write anything.

## Building it

You need the **.NET 10 SDK**. Every project targets `net10.0`
(`Directory.Build.props`). Packages restore from nuget.org only (`nuget.config`), so no
other feed is needed.

```bash
git clone https://github.com/ImmersiveFusion/deepcube-mcp-server.git
cd deepcube-mcp-server

dotnet build src/IF.APM.App.MCP.slnx
```

To run your build against a real grid you need a personal access token, passed in
`IF_Token` (see the [reference](docs/reference.md#personal-access-tokens)). The
repository's `.vscode/mcp.json` runs the server from source with `dotnet run` and
prompts for the token, so in VS Code you can iterate without publishing.

To build the single-file binary the way a release does, for your own platform:

```bash
dotnet publish src/IF.APM.App.MCP.Server/IF.APM.App.MCP.Server.csproj \
  --configuration Release --runtime <rid> --self-contained true \
  -p:PublishSingleFile=true -p:IncludeNativeLibrariesForSelfExtract=true \
  -p:EnableCompressionInSingleFile=true -p:DebugType=none \
  --output ./publish
```

Replace `<rid>` with `win-x64`, `win-arm64`, `linux-x64`, `linux-arm64`, `osx-x64` or
`osx-arm64`. The output is one file, `publish/dcp` (`dcp.exe` on Windows).

## Running the tests

```bash
dotnet test src/IF.APM.App.MCP.slnx
```

The suite lives in `tests/IF.APM.App.MCP.Server.UnitTests` and covers startup, tool
registration, the tool surface, parity with the DeepCube client's
assistant, and each tool group. **If you change behaviour in
`src/IF.APM.App.MCP.Server`, add or update a test.**

CI (`.github/workflows/ci.yml`) runs on every pull request and push to `main`:

- **test** runs the same `dotnet test` command.
- **package** publishes a self-contained `linux-x64` single file and checks that the
  output is exactly one file, `dcp`, and that with no credential it stops with the
  one-line `dcp: No credential was provided` message and exit code 1.

## Never commit a token or a key

A personal access token or a grid API key lets anyone who holds it read or send that
grid's telemetry. Do not put one in a commit, a test fixture, a config file, or an
issue. Prefer a client that prompts for the token (as `.vscode/mcp.json` does) over one that stores it in a file. If you think you have
committed one, say so immediately rather than quietly force-pushing; see the
[security policy](https://github.com/ImmersiveFusion/.github/blob/main/SECURITY.md).

## Where things live

| Path | What it is |
|---|---|
| `src/IF.APM.App.MCP.Server/Program.cs` | Startup: reads `IF_` settings, checks the credential, registers the MCP server over stdio |
| `src/IF.APM.App.MCP.Server/Bootstrapper.cs` | Startup checks of the credential, and the default API host |
| `src/IF.APM.App.MCP.Server/Tools/` | The MCP tools, one class per group, and `ToolGuards.cs` for shared input checks |
| `src/IF.APM.App.MCP.Server/Charts/` | The chart catalog behind `GetAvailableCharts` |
| `tests/IF.APM.App.MCP.Server.UnitTests/` | The test suite |
| `docs/` | Reference and how-to guides |
| `.github/workflows/ci.yml` | Pull request checks |
| `.github/workflows/build.yml` | The release: on a version tag, tests, builds six platform archives, and publishes a GitHub release |

## Pull requests

- Branch from `main`.
- Keep the change focused. One idea per pull request reviews faster than three.
- Say how you tested it. "Added a test" or "ran it against my grid from Claude Code"
  both work; "did not test" is an acceptable answer, just say it.
- If you add, rename or change a tool, update `docs/reference.md` in the same pull
  request.
- CI must be green: both the **test** and **package** checks are required.
- **Sign every commit** (see below). One unsigned commit blocks the merge.

## Commit signing and branch rules

`main` requires a **verified signature on every commit**, so a single unsigned commit
anywhere in your branch blocks the merge even after the change is approved. Commits made
in the GitHub web editor are signed automatically; commits pushed from your own machine
are not, unless you have set that up. If you already push over SSH, reuse that key:

```bash
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519.pub
git config --global commit.gpgsign true
```

Then add that same public key to <https://github.com/settings/keys> a second time as a
**signing** key. `git log --show-signature -1` confirms it locally, and every commit in
the pull request should show a green **Verified** badge.

Already pushed something unsigned? `git rebase --exec 'git commit --amend --no-edit -S' main`
re-signs the branch, then force-push it with lease.

The rest of what `main` enforces: linear history (rebase onto `main`, do not merge it
into your branch), one approving review from a code owner, all review threads resolved,
and squash or rebase merges only. A new push dismisses existing approvals, so batch your
review fixes into one push where you can.

The full version, including the GPG route, is in the
[organization contribution guide](https://github.com/ImmersiveFusion/.github/blob/main/CONTRIBUTING.md).

## Licence

The DeepCube MCP Server is MIT licensed. By contributing you agree that your
contribution is licensed under the same terms.
