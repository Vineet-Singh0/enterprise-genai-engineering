---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENG-06.01
  - ENG-06.02
  - ENG-06.03
  - ENG-06.04
  - ENG-06.05
  - ENG-06.06
  - ENG-06.07
  - ENG-06.08
  - ENG-06.09
  - ENG-06.10
  - ENG-06.README
concepts_recalled:
  - Network layers addressing and transport
  - DNS HTTP HTTPS and REST
  - Request response lifecycle and APIs
  - Serialization and distributed troubleshooting
---

# Cheatsheet — ENG-06 Networking Fundamentals

> **Mode:** compress · Does **not** own cloud VPC, K8s networking, load-balancer design, or PROD ops stacks

## Chapter

`ENG-06` — Networking Fundamentals

## Core Definition

- **Networking:** enable processes/machines to exchange messages via protocols.
- **Addressing:** IP (host) + port (process) → socket endpoint.
- **Transport trade-off:** TCP provides ordered, reliable byte streams with state/overhead; UDP is lightweight datagram delivery with fewer guarantees.
- **DNS:** resolve names → addresses; caches/TTL trade freshness vs efficiency.
- **HTTP/HTTPS:** application request/response; HTTPS adds TLS confidentiality/integrity.
- **REST:** architectural constraints for resource-oriented APIs—not synonymous with “any HTTP API.”
- **Serialization:** encode structured data for interchange (format trade-offs: size, schema, readability).

## Mental Model

```text
Name (DNS) → address:port (socket)
  → transport (TCP/UDP)
  → app protocol (HTTP/S)
  → API/resource + serialized payload
  → response / failure at a specific layer
Diagnose: which boundary failed (DNS, TCP, TLS, HTTP, app, dependency)?
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| IP vs port vs socket | Host vs process vs endpoint |
| TCP vs UDP | Reliability/state vs lightweight datagrams |
| HTTP vs HTTPS | Message exchange vs secured transport |
| REST principles vs “an API” | Architecture style ≠ any endpoint |
| Connectivity vs application success | TCP up ≠ correct business response |
| ENG-06 foundations vs PROD/ENT networking | Diagnosis basics ≠ prod LB/VPC/enterprise integration design |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| TCP | Reliability, ordering | Latency/state; head-of-line effects |
| UDP | Low overhead | App must handle loss/reorder |
| Aggressive DNS TTL cache | Fewer lookups | Stale endpoints after change |
| Verbose JSON serialization | Debuggability | Payload size/cost |
| Tight timeouts | Fail fast | False failures under load |

## Common Failure Modes

- DNS OK but wrong target / stale TTL → app talks to old host
- TCP connect fails vs TLS handshake fails vs HTTP 5xx — different layers
- Treating HTTP 200 as end-to-end success while dependency timed out upstream
- Serialization mismatch (types, timestamps, encodings) after “network works”
- Debugging multiple hypotheses at once (no systematic isolation)

## Interview Traps

- “REST means JSON over HTTP”
- “If ping works, the API works”
- Blaming “the network” without naming the failing boundary
- Turning every GenAI call into a networking lecture (LLM/PROD own serving details)

## High-Value Interview Questions

1. How do you distinguish DNS, TCP, TLS, and HTTP failures?
2. When is UDP appropriate despite lacking TCP guarantees?
3. Why isn’t every HTTP API automatically RESTful?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Layers / why networks | [`docs/01-ENG/ENG-06-Networking-Fundamentals/01-Networking-Basics.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/01-Networking-Basics.md) | Compressed |
| TCP/IP, ports, sockets | [`docs/01-ENG/ENG-06-Networking-Fundamentals/02-TCP-IP-Fundamentals.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/02-TCP-IP-Fundamentals.md) | Compressed |
| DNS | [`docs/01-ENG/ENG-06-Networking-Fundamentals/03-DNS-Fundamentals.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/03-DNS-Fundamentals.md) | Compressed |
| HTTP / HTTPS | [`docs/01-ENG/ENG-06-Networking-Fundamentals/04-HTTP-Fundamentals.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/04-HTTP-Fundamentals.md) · [`05-HTTPS-Fundamentals.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/05-HTTPS-Fundamentals.md) | Compressed |
| REST / lifecycle / APIs | [`06-REST-Principles.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/06-REST-Principles.md) · [`07-Request-Response-Lifecycle.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/07-Request-Response-Lifecycle.md) · [`08-APIs-and-Network-Communication.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/08-APIs-and-Network-Communication.md) | Compressed |
| Serialization / distributed debug | [`09-Serialization-Fundamentals.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/09-Serialization-Fundamentals.md) · [`10-Distributed-Communication-Basics.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/10-Distributed-Communication-Basics.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-06-Networking-Fundamentals/README.md`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/README.md) | Boundaries |

## Notes

- Production connectivity/reliability depth → PROD. Enterprise integration → ENT-06. LLM provider calls use these foundations; provider/serving details stay in LLM/PROD.
