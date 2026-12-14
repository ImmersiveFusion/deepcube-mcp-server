# DeepCube MCP Server reference

The facts in one place: the binary, its configuration, its startup errors and its
tools. To set it up for the first time, follow the [quick start](../README.md#quick-start).

## The binary

| Item | Value |
|---|---|
| Name | `dcp` (`dcp.exe` on Windows) |
| Transport | MCP over stdio. Standard output carries the protocol; all logging goes to standard error |
| Runtime | Self-contained single file. No .NET runtime needed on the machine that runs it |
| Arguments | None required |

### Release archives

Each [release](https://github.com/ImmersiveFusion/deepcube-mcp-server/releases) carries
one zip per platform. Each zip holds `dcp` (or `dcp.exe`), `LICENSE` and `README.md`.

| Platform | Archive |
|---|---|
| Windows (Intel/AMD) | `dcp-windows-amd64.zip` |
| Windows (ARM) | `dcp-windows-arm64.zip` |
| Linux (Intel/AMD) | `dcp-linux-amd64.zip` |
| Linux (ARM) | `dcp-linux-arm64.zip` |
| macOS (Apple silicon) | `dcp-darwin-arm64.zip` |
| macOS (Intel) | `dcp-darwin-amd64.zip` |

The macOS binaries are not notarized.

## Configuration

Read from environment variables with the `IF_` prefix. Set exactly one of `IF_Token`
and `IF_ApiKey`.

| Variable | Required | Default | Effect |
|---|---|---|---|
| `IF_Token` | yes, unless `IF_ApiKey` is set | none | A personal access token for the grid to read. Every tool reads that grid |
| `IF_ApiKey` | no | none | A grid API key created before October 2026 and never rotated, which still reads. Newer keys can only send telemetry and are refused |
| `IF_BaseUrl` | no | `https://web.deepcube.ai` | The DeepCube API the server talks to |

### Personal access tokens

A personal access token is bound to one grid and lasts up to 90 days; create a new one
when it expires. Creating tokens yourself in DeepCube is coming soon. Until then, contact
DeepCube support for a token for your grid, or use a grid API key that still reads (see
`IF_ApiKey` above).

## Startup errors

The server checks its credential before it starts serving. If the check fails it
exits with code 1 and writes one line, starting `dcp:`, to standard error. An MCP client
usually shows this only as a failed or closed connection, so run `dcp` in a terminal
with the same variables to read it.

| Message starts with | Cause |
|---|---|
| `dcp: No credential was provided.` | Neither `IF_Token` nor `IF_ApiKey` is set |
| `dcp: Set IF_Token or IF_ApiKey, not both.` | Both are set |
| `dcp: The value of IF_Token is not a personal access token.` | `IF_Token` holds something else, such as a grid API key |
| `dcp: This grid API key can only send telemetry` | The key in `IF_ApiKey` cannot read. Use a personal access token |
| `dcp: The token in IF_Token can only send telemetry` | The token cannot read. Create a personal access token for reading the grid |
| `dcp: ... is not bound to a grid.` | The credential is not for one grid. Create the token for one grid |
| `dcp: could not reach the DeepCube API at` | With `IF_ApiKey`, the server could not reach `IF_BaseUrl` at startup. Check the network, or the value of `IF_BaseUrl` |

An expired personal access token also stops the server at startup. That error is
longer than one line, and says the token is expired; create a new token.

With `IF_Token`, the server does not contact the API until the first tool call, so a
token the API refuses shows up there, as an `error` in the tool's result, rather than at
startup.

## Tools

Every tool reads; none changes anything in your grid. The tool names match the ones the
assistant in the DeepCube client uses, so a prompt written for one works with the other.

Time ranges are capped at 7 days and are converted to UTC before they reach the API. A
tool that fails returns a JSON object with an `error` field and no internal exception
detail. Trace and span IDs must be hex strings.

### Health and diagnosis

| Tool | Answers |
|---|---|
| `GetSystemHealth` | "Is everything ok?" Per-service state, error rates, Apdex, top errors. The broadest of the health tools. |
| `GetDiagnosis` | "What's wrong?" Recent errors grouped by root cause and ranked by severity. |
| `GetServiceMap` | "What services are running?" Topology with per-service health and dependencies. |
| `GetPressurePoints` | "What's about to break?" Services ranked by composite pressure against a baseline. |
| `GetTrendAnalysis` | "Is latency getting worse?" Per-service improving, stable or degrading classification. |
| `GetAlertSummary` | "Should someone be paged?" Alert status derived from health thresholds. |
| `GetIncidentTimeline` | "What happened?" Chronological reconstruction of an incident. |
| `GetServiceDetail` | "How is a given service doing?" One service in depth. |
| `GetSlowestEndpoints` | "What's slow?" Top 20 endpoints by P99 latency. |
| `GetDeploymentCorrelation` | "Was there a deployment?" New versions, services, endpoints, hosts. |
| `GetComparison` | "Is this normal?" Current window against a baseline window. |

### Traces and logs

| Tool | Returns |
|---|---|
| `GetTraceFilterFacets` | Filterable dimensions for trace queries in a range. |
| `GetLogFilterFacets` | Filterable dimensions for log queries in a range. |
| `GetTraces` | Root trace entries in a time range. |
| `GetTrace` | One trace entry by span ID. |
| `GetTraceSpans` | The full call tree for a trace ID. |
| `GetTraceSpanTags` | OpenTelemetry attributes for a span. |
| `GetTraceSpanEvents` | Span events, including exceptions and stack traces. |
| `GetTraceErrors` | Error records for a trace. |
| `GetTraceLogs` | Log entries correlated to a trace. |
| `GetLogs` | Log entries in a time range. |
| `GetLog` | One log entry by span ID. |

### Charts and grid

| Tool | Returns |
|---|---|
| `GetAvailableCharts` | The chart catalog, with the chart IDs that `GetRangeData` accepts. |
| `GetRangeData` | Time-series points for a chart ID over a range. |
| `GetDashboard` | A dashboard definition with its layout and charts. |
| `GetGridInfo` | Metadata about the current grid. |
