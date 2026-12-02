---
artifact_type: lab
mode: apply
lab_id: LAB-04
type: integrate
domains: [AGT, ENG]
canonical_lessons:
  primary: [AGT-08.01, AGT-08.02, AGT-03.01]
  supporting: [AGT-03.02, AGT-03.03, ENG-06.01]
  reference_only: [AGT-08.03, AGT-09.README]
concepts_applied:
  - Capability exposure via MCP
  - Tool discovery and structured invocation
  - Client/server boundary and error surfacing
  - Protocol interoperability vs in-process function calls
difficulty: intermediate
estimated_time: 3-5 hours
execution_modes: [mock]
project_story_candidate: false
---

# LAB-04 — MCP Server and Client

> **Mode:** apply · Does **not** own AGT-08 concepts · Canonical teaching remains in `docs/`  
> **SDK:** official MCP Python SDK v2 (`mcp>=2.3,<3`) — verified before implementation

## Goal

Build a minimal local MCP server + client and observe:

## Concepts Applied

- MCP tool exposure and discovery
- Structured tool invocation across a protocol boundary
- Explicit client-side handling of `is_error` results
- Capability boundary (unexposed tools cannot succeed)

## Learning Objectives

Through implementation, the learner should observe:

```text
Client → discover tools → structured call → Server executes → structured result/error → Client
```

Understand the interoperability boundary—not agent loops (LAB-03) and not A2A.

## Engineering Problem / Scenario

You need to expose a few deterministic policy/calc tools across a protocol boundary so any MCP-compatible client can discover and invoke them with structured arguments and explicit failures.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| AGT | primary — capability interfaces + MCP interoperability |
| ENG | supporting — client/server API engineering |

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Capability interfaces | [`AGT-08.01`](../../../../docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md) | primary — what the server exposes |
| MCP tool interoperability | [`AGT-08.02`](../../../../docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/02-Model-Context-Protocol-MCP-and-Tool-Interoperability.md) | primary — discovery + call |
| Tool contracts | [`AGT-03.01`](../../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md) | primary — schema/args boundary |
| Invocation / failures | AGT-03.02 / AGT-03.03 | supporting — call + error observation |
| A2A | AGT-08.03 / AGT-09.README | reference_only — **not built** |

## MCP vs Ordinary Function Call

```text
Local function call
→ same process / same runtime boundary

MCP interaction
→ capability exposed across a protocol-defined interface
  (discoverable tools, structured args, structured results/errors)
```

MCP is **AI app/agent ↔ external capabilities**.  
It is **not** automatically agent-to-agent. A2A remains reference-only.

## Verified SDK / API (do not invent)

Source of truth used for this lab:

- Docs: [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/) (v2 stable)
- Package: `mcp` **2.3.0** verified in this environment (`mcp>=2.3,<3`)
- Server: `from mcp.server import MCPServer` then `@mcp.tool()` + `mcp.run()` (stdio default)
- Client: `from mcp import Client` — `async with Client(server_or_stdio) as client`
- In-memory tests: `Client(mcp)` per [Testing](https://py.sdk.modelcontextprotocol.io/get-started/testing/)
- Result field: `CallToolResult.is_error` / `structured_content` (snake_case in v2)

v1 note: `FastMCP` was renamed to `MCPServer`. This lab uses v2 only.

## Prerequisites

- AGT-08 and AGT-03 chapter READMEs
- LAB-03 helpful for runtime contrast, not required to import
- Python ≥ 3.10 + `uv`

## Difficulty

`intermediate`

## Estimated Time

`3–5 hours`

## Architecture / Mental Model

```text
MCP Client                         MCP Server (MCPServer)
   |                                    |
   |-- list_tools --------------------→ | exposes lookup_policy, add, boom
   |←-- tool list ---------------------|
   |-- call_tool(name, args) ---------→ | validate → execute / ToolError
   |←-- CallToolResult (is_error?) ----|
```

Default lab path uses **in-memory** `Client(server)` (same Client API, no port).  
Optional `--demo stdio` launches `server.py` as a subprocess over stdio.

## Project Structure

```text
mcp-server-client-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/
    ├── server.py       # MCPServer + tools
    ├── client_ops.py   # discovery/call helpers + scenarios
    └── __main__.py     # demo entry
```

## Environment / Dependencies

```bash
# from this lab directory
uv run --with 'mcp>=2.3,<3' --python 3.12 python run_tests.py
```

Or install from `requirements.txt` into a local venv. No paid API / cloud account.

## Implementation Steps

1. Read `server.py` — note protocol concepts (`tool` exposure) vs SDK decorators.
2. Read `client_ops.py` — discovery, call, `is_error` checking.
3. Run in-memory demo; inspect JSON report.
4. Optional: `--demo stdio` for subprocess transport smoke.
5. Contrast with LAB-03 in-process registry (same machine, different boundary).

## How to Run

```bash
cd interview-readiness/labs/AGT/mcp-server-client-mini
uv run --with 'mcp>=2.3,<3' --python 3.12 python -m src --demo inmemory
uv run --with 'mcp>=2.3,<3' --python 3.12 python -m src --demo both
uv run --with 'mcp>=2.3,<3' --python 3.12 python run_tests.py
```

## Expected Behavior

Lab-scale measurement, not a production benchmark.

In-memory demo should show roughly:

```text
discovered_tools: ["add", "boom", "lookup_policy"]
success.ok: true (VPN / MFA text)
unknown_tool.ok: false
invalid_input.ok: false
server_failure.ok: false
capability_boundary.unexposed_call_failed: true
```

## Tests

```bash
uv run --with 'mcp>=2.3,<3' --python 3.12 python run_tests.py
```

Covers: registration/discovery, success, unknown tool, invalid input, server failure, structured add result.

## Failure Modes

| Case | Observation |
|---|---|
| Unknown capability | `is_error=True`, unknown-tool message |
| Invalid input | validation error text; `is_error=True` |
| Server-side `ToolError` | client sees failure text; must check `is_error` |
| Unexposed tool | cannot succeed — capability boundary |

## Engineering Trade-offs

- In-memory Client vs stdio: faster tests vs “real” transport bytes
- SDK convenience (`MCPServer`) vs raw protocol types
- Explicit `is_error` handling vs assuming exceptions (tools don’t raise to the client)

## Production Perspective

Authn/z, multi-tenant isolation, deployment topology, and gateway policy are out of scope (ENT/PROD). This lab only proves discover → invoke → observe over MCP.

## Interview Questions

1. Why isn’t an in-process function call “the same as” MCP?
2. What does tool discovery give you that a hard-coded import does not?
3. How should a client treat `is_error=True`?
4. Where does MCP stop and A2A begin?
5. How does LAB-03’s registry differ from LAB-04’s protocol boundary?

## Limitations

- No auth, no HTTP deployment, no multi-agent A2A
- Tiny deterministic tools only
- Does not re-teach agent runtime loops

## Extensions

- Streamable HTTP transport (after stdio baseline)
- Resource/prompt surfaces (optional; keep tools primary)

## Cleanup / Reset

No cloud resources. Stop any leftover `python server.py` stdio process if started manually.

## Ownership Reminder

This lab **applies** AGT-08/AGT-03. It is not a second MCP textbook and not an A2A lab.
