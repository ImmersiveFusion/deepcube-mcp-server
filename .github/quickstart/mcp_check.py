"""Talk MCP to a local dcp over stdio and check the tool list against docs/reference.md.

Usage: python3 mcp_check.py <path-to-dcp>

The server is started with a stand-in token made here, signed with a random key
that exists only for this run. It passes the server's startup checks, and the
server does not call the DeepCube API until a tool is called, which this script
never does. IF_BaseUrl points at a closed local port as a second guard, so
nothing can reach a real DeepCube host.
"""

import base64
import hashlib
import hmac
import json
import os
import queue
import secrets
import subprocess
import sys
import threading
import time
import uuid

# The 26 tools docs/reference.md lists, in its order.
EXPECTED_TOOLS = [
    "GetSystemHealth", "GetDiagnosis", "GetServiceMap", "GetPressurePoints",
    "GetTrendAnalysis", "GetAlertSummary", "GetIncidentTimeline", "GetServiceDetail",
    "GetSlowestEndpoints", "GetDeploymentCorrelation", "GetComparison",
    "GetTraceFilterFacets", "GetLogFilterFacets", "GetTraces", "GetTrace",
    "GetTraceSpans", "GetTraceSpanTags", "GetTraceSpanEvents", "GetTraceErrors",
    "GetTraceLogs", "GetLogs", "GetLog",
    "GetAvailableCharts", "GetRangeData", "GetDashboard", "GetGridInfo",
]

TIMEOUT_S = 60


def fail(message):
    print(f"README reference, tool list: {message}", file=sys.stderr)
    sys.exit(1)


def b64url(data):
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def stand_in_token():
    # Same shape as the unit tests' tokens (tests/.../BootstrapperTests.cs).
    header = {"alg": "HS256", "typ": "JWT"}
    now = int(time.time())
    payload = {"gsid": str(uuid.uuid4()), "scp": "member", "iat": now, "nbf": now, "exp": now + 3600}
    signing_input = f"{b64url(json.dumps(header).encode())}.{b64url(json.dumps(payload).encode())}"
    signature = hmac.new(secrets.token_bytes(32), signing_input.encode(), hashlib.sha256).digest()
    return f"{signing_input}.{b64url(signature)}"


def main():
    if len(sys.argv) != 2:
        fail("usage: mcp_check.py <path-to-dcp>")

    env = dict(os.environ)
    env.pop("IF_ApiKey", None)
    env["IF_Token"] = stand_in_token()
    env["IF_BaseUrl"] = "http://127.0.0.1:9"

    proc = subprocess.Popen(
        [sys.argv[1]], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True, bufsize=1)

    lines = queue.Queue()
    threading.Thread(target=lambda: [lines.put(l) for l in proc.stdout], daemon=True).start()
    stderr_lines = []
    threading.Thread(target=lambda: [stderr_lines.append(l) for l in proc.stderr], daemon=True).start()

    def send(message):
        proc.stdin.write(json.dumps(message) + "\n")
        proc.stdin.flush()

    def wait_for(request_id):
        deadline = time.monotonic() + TIMEOUT_S
        while time.monotonic() < deadline:
            if proc.poll() is not None:
                fail(f"dcp exited with code {proc.returncode}: {''.join(stderr_lines).strip()}")
            try:
                line = lines.get(timeout=1)
            except queue.Empty:
                continue
            try:
                message = json.loads(line)
            except json.JSONDecodeError:
                fail(f"standard output carried something that is not JSON-RPC: {line.strip()}")
            if message.get("id") == request_id:
                return message
        fail(f"no answer to request {request_id} within {TIMEOUT_S} seconds")

    try:
        send({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-06-18",
            "capabilities": {},
            "clientInfo": {"name": "quickstart-check", "version": "1.0"},
        }})
        init = wait_for(1)
        if "result" not in init:
            fail(f"initialize failed: {init}")
        server = init["result"].get("serverInfo", {})
        print(f"initialize: OK, server {server.get('name')} {server.get('version')}, "
              f"protocol {init['result'].get('protocolVersion')}")

        send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        send({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        listed = wait_for(2)
        if "result" not in listed:
            fail(f"tools/list failed: {listed}")

        names = [tool["name"] for tool in listed["result"].get("tools", [])]
        print(f"tools/list: {len(names)} tools")
        for name in sorted(names):
            print(f"  {name}")

        missing = sorted(set(EXPECTED_TOOLS) - set(names))
        extra = sorted(set(names) - set(EXPECTED_TOOLS))
        if missing or extra or len(names) != len(EXPECTED_TOOLS):
            fail(f"expected the {len(EXPECTED_TOOLS)} tools in docs/reference.md; "
                 f"missing {missing or 'none'}, not documented {extra or 'none'}")
        print("README reference, tool list: OK")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    main()
