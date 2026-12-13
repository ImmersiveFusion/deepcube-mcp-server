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

Read from environment variables with the `IF_` prefix.

| Variable | Required | Default | Effect |
|---|---|---|---|
| `IF_ApiKey` | yes | none | The DeepCube API key for the grid to read. The server exchanges it for an access token at startup, and the token decides which grid every tool reads |
| `IF_BaseUrl` | no | `https://api-azure.deepcube.ai` | The DeepCube API the server talks to |

## Startup errors

The server checks the key before it starts serving. If the check fails it exits, and the
reason is written to standard error. An MCP client usually shows this only as a failed
or closed connection, so run `dcp` in a terminal with the same variables to read it.

| Message contains | Cause |
|---|---|
| `API Key was not provided` | `IF_ApiKey` is not set, or is empty |
| `Grid secondary ID not found in token` | The key was accepted, but the token it returned names no grid |
| `Invalid grid secondary ID format in token` | The token's grid identifier is malformed |

A key the API rejects, an expired token, or an unreachable `IF_BaseUrl` also stops the
server at startup, with the underlying error on standard error.

## Tools

Every tool reads; none changes anything in your grid. The tool names match the ones the
assistant in the DeepCube client uses, so a prompt written for one works with the other.

Time ranges are capped at 7 days and are converted to UTC before they reach the API. A
tool that fails returns a JSON object with an `error` field and no internal exception
detail. Trace and span IDs must be hex strings.

### Health and diagnosis

| Tool | Answers |
|---|---|
| `GetSystemHealth` | "Is everything ok?" Per-service state, error rates, Apdex, top errors. Start here. |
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
| `GetAvailableCharts` | The chart catalog. Call this first to get valid chart IDs. |
| `GetRangeData` | Time-series points for a chart ID over a range. |
| `GetDashboard` | A dashboard definition with its layout and charts. |
| `GetGridInfo` | Metadata about the current grid. |
