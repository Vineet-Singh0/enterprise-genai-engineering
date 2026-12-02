# Lab Phase 2 Report — LAB-03 + LAB-04

**Mode:** Controlled Lab Generation — Phase 2  
**Scope:** LAB-03 Agent Runtime · LAB-04 MCP only  
**Stop condition:** met (no LAB-05+)

---

## LAB-03

### Identity / path

| Field | Value |
|---|---|
| lab_id | LAB-03 |
| title | Agent Runtime and Tool Loop |
| type | build |
| path | `interview-readiness/labs/AGT/agent-runtime-tool-loop-mini/` |

### Seed expansion

Expanded existing seed **in place** (not replaced):

| Area | Change |
|---|---|
| `tools.py` | added `boom` failure tool (Scenario D) |
| `decide.py` | tool-failure / validation stop policies; clearer scenario goals |
| `runtime.py` | `RuntimeState` propagation; precise termination statuses |
| `__main__.py` | STEP trace format; `tool_failure` demo |
| `run_tests.py` | behavioral coverage expanded |
| `README.md` | full lab contract + ownership mapping |

Preserved: deterministic rule router, registry contracts, no-progress detector, step budget, success/unknown/loop demos.

### Canonical mapping

```yaml
primary: [AGT-02.01, AGT-02.02, AGT-02.03, AGT-03.01, AGT-03.02, AGT-03.03]
supporting: [AGT-01.01, ENG-08.01, LLM-05.06]
reference_only: [AGT-11.01, PROD-06.README]
```

### Domains

AGT (primary), LLM (map supporting — decision is **not** an LLM), ENG (supporting).

### Dependencies

stdlib only. No LangGraph/LangChain/paid API.

### Tests

```text
uv run --python 3.12 python run_tests.py
→ 6 passed, 0 failed
```

### Measured demos

```text
uv run --python 3.12 python -m src --demo all

success:      status=completed; sum=5.0
unknown:      status=terminated_unknown_tool
loop:         status=terminated_no_progress (3 identical failing lookups)
tool_failure: status=terminated_tool_failure (boom execution_error)
```

Lab-scale measurement, not a production benchmark.

### Failure scenarios

A success · B unknown tool · C no-progress/loop · D tool failure — all runnable.

### Limitations

- Rule policy ≠ LLM agent (explicitly labeled teaching substitute)
- No durable state / approval / AGT-11 containment platform
- In-process tools only (MCP is LAB-04)

---

## LAB-04

### Identity / path

| Field | Value |
|---|---|
| lab_id | LAB-04 |
| title | MCP Server and Client |
| type | integrate |
| path | `interview-readiness/labs/AGT/mcp-server-client-mini/` |

### Verified MCP SDK/API source

| Item | Verified value |
|---|---|
| Docs | https://py.sdk.modelcontextprotocol.io/ (v2 stable) |
| Package | `mcp` **2.3.0** (`mcp>=2.3,<3`) |
| Server | `from mcp.server import MCPServer` + `@mcp.tool()` + `mcp.run()` (stdio default) |
| Client | `from mcp import Client` — in-memory `Client(server)` and `StdioServerParameters` |
| Results | `CallToolResult.is_error` / `structured_content` (snake_case) |
| Errors | `ToolError` → `is_error=True` result (client must check; tools don’t raise to caller) |

v1 `FastMCP` renamed to `MCPServer` — lab uses v2 only.

### Implementation approach

- Tiny `MCPServer` exposing `lookup_policy`, `add`, `boom`
- Default demo/tests via in-memory `Client(server)`
- Optional `--demo stdio` subprocess smoke
- No agent loop duplication from LAB-03; focus = protocol boundary

### Canonical mapping

```yaml
primary: [AGT-08.01, AGT-08.02, AGT-03.01]
supporting: [AGT-03.02, AGT-03.03, ENG-06.01]
reference_only: [AGT-08.03, AGT-09.README]
```

(A2A not built.)

### Domains

AGT (primary), ENG (supporting).

### Dependencies

`mcp>=2.3,<3` (subject of the lab). No paid API / cloud.

### Tests

```text
uv run --with 'mcp>=2.3,<3' --python 3.12 python run_tests.py
→ 6 passed, 0 failed
```

### Measured demos

**In-memory:**

```text
discovered_tools: [add, boom, lookup_policy]
success.ok: true (VPN/MFA text)
unknown_tool.ok: false ("Unknown tool: not_exposed")
invalid_input.ok: false (validation errors)
server_failure.ok: false
capability_boundary.unexposed_call_failed: true
```

**Stdio smoke:**

```text
transport: stdio
discovered_tools: [add, boom, lookup_policy]
add_ok: true; structured.result: 5
```

### Failure scenarios

Unknown capability · invalid input · server-side ToolError · unexposed tool boundary.

### Limitations

- No auth / HTTP production deploy / A2A
- Tiny deterministic tools
- Not a runtime-loop lab

---

## Cross-Lab Validation

| Check | Result |
|---|---|
| Ownership | Labs apply docs; no re-teach |
| Boundaries | LAB-03 = runtime/tools; LAB-04 = protocol interoperability; AGT-11/A2A reference-only |
| Duplication | LAB-04 does not re-implement agent loops |
| Reproducibility | Local, deterministic; LAB-03 stdlib; LAB-04 pinned mcp v2 |
| Framework discipline | LAB-03 framework-free; LAB-04 uses MCP SDK only because MCP is the subject |
| Multi-domain | LAB-03 AGT/LLM/ENG; LAB-04 AGT/ENG — portfolio still covers seven domains |
| Progression | LAB-01→02 retrieval · LAB-03 runtime · LAB-04 MCP |

---

## Validation Commands

```text
validate-labs: OK (labs_in_map=13 domains_represented=['AGT', 'AIF', 'ENG', 'ENT', 'LLM', 'PROD', 'RET'])
validate-generated-artifacts: OK (153 files)
validate-links: checked=2150 missing=0
validate-ownership: OK
  (canonical_owner_concepts=236; override_chapters=28; ambiguous=0; blocked=0)
```

---

## Manifest updates (Phase 2 only)

- LAB-03 / LAB-04 → `status: implemented`
- LAB-04 `seed_path` + `existing_seeds` entry added
- LAB-04 dependencies note includes `mcp>=2.3,<3`
- LAB-05+ entries unchanged

---

## Regression

```text
docs/: unchanged
LAB-01: unchanged (not edited this phase)
LAB-02: unchanged (not edited this phase)
cheatsheets/: unchanged (73 files)
interview/: unchanged (75 files)
LAB-05+: not generated
```

---

## Verdict

```text
READY FOR PHASE 3
```

**STOP.** Do not generate LAB-05+.
