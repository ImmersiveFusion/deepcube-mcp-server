# Changelog

Notable changes to the DeepCube MCP Server. Each entry is derived from the git tags and
the commits between them; dates are the dates of the tagged commits. Binaries for each
version are on the
[GitHub releases page](https://github.com/ImmersiveFusion/deepcube-mcp-server/releases).

## Unreleased

### Changed

- The server reads with a personal access token, set in `IF_Token`. A grid API key in
  `IF_ApiKey` still works if it can read (keys created before October 2026 and never
  rotated); a key that can only send telemetry is refused at startup with a message
  saying to use a personal access token.
- The default API is `https://web.deepcube.ai`. `IF_BaseUrl` still overrides it.
- A startup failure is one line on standard error, starting `dcp:`, and exit code 1,
  instead of a stack trace.
- The test dependency FluentAssertions is pinned to 7.2.2, the Apache-2.0 licensed line.

### Documentation

- The README is now a landing page with a quick start and a copy-and-paste install
  block. New `docs/reference.md` and `docs/how-to/connect-an-mcp-client.md`,
  plus this changelog and a CONTRIBUTING guide.

## 0.2.1 (2026-09-07)

### Changed

- Pull requests now run the tests and a packaging check that the published binary is a
  single self-contained `dcp` that starts as far as its key check.
- A CODEOWNERS file makes code owner review apply.

## 0.2.0 (2026-09-02)

### Added

- The tool set now matches the assistant in the DeepCube client, under the same names.

### Changed

- The server ships as a single self-contained executable named `dcp`, one archive per
  platform.

## 0.1.3 (2026-08-10)

### Changed

- Renamed to DeepCube throughout, with updated hosts and links.

## 0.1.2 (2026-07-25)

### Documentation

- Fixed the README heading hierarchy and a corrupted contact line.

## 0.1.1 (2026-04-02)

### Fixed

- The release workflow zips the publish output so it can be attached to the release.

## 0.1.0 (2026-04-02)

### Added

- First release: an MCP server over stdio that reads telemetry from a DeepCube grid,
  with diagnostics tools, unit tests, and a release workflow that builds for several
  platforms.
- Targets .NET 10. The solution uses the `.slnx` format.
