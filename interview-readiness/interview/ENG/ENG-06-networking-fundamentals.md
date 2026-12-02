---
artifact_type: interview-question-set
mode: test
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
concepts_tested:
  - Network layers addressing and transport
  - DNS HTTP HTTPS and REST
  - Request response lifecycle and APIs
  - Serialization and distributed troubleshooting
---

# Interview Set — Networking Fundamentals (ENG-06)

> **Mode:** test · Canonical teaching remains in ENG-06  
> Production networking/ops and enterprise integration are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-06 lesson interview sections.
- **New IR framing** for layered diagnosis and boundary questions.

---

## Q1 — Definition

### Question
What is the difference between an IP address, a port, and a socket, and why does an API client need all three concepts?

### Expected Answer
An IP address names a host (or interface) on a network; a port selects an application endpoint on that host; a socket is the local/remote addressing combination used as a communication endpoint (commonly address + port, plus protocol). An API client must resolve or know the host and target the correct process port—knowing “the server’s IP” alone does not say which service should answer. Misconception: using the three terms interchangeably as “where the server is.” Boundary: NAT and load-balancer topology deepen in ops domains. Decision: when connectivity fails, verify host reachability and listening port separately before blaming application code.

### What the Interviewer Is Testing
Addressing precision.

### Common Weak Answer
Using the three terms interchangeably as “where the server is.”

### Canonical Lesson
- ID: `ENG-06.02`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/02-TCP-IP-Fundamentals.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Trade-off

### Question
When would you choose UDP over TCP, and what failure mode makes that choice inappropriate?

### Expected Answer
Choose UDP when low overhead and datagram semantics matter more than transport-level reliability and ordering—e.g., some real-time or streaming cases where the application tolerates or repairs loss. TCP’s connection state, retransmission, and ordering cost latency and complexity that are justified when correctness requires reliable ordered delivery and reinventing those guarantees in the app is uneconomical. Misconception: “TCP is always better because it’s reliable.” Decision: pick UDP only with an explicit loss/ordering story; otherwise prefer TCP and keep reliability in the transport. Deep WAN tuning and QoS are outside ENG-06 ownership.

### What the Interviewer Is Testing
Transport trade-off judgment.

### Common Weak Answer
“TCP is always better because it’s reliable.”

### Canonical Lesson
- ID: `ENG-06.02`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/02-TCP-IP-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q3 — Why

### Question
Why can DNS caching improve performance yet cause hard-to-debug outages after an endpoint change?

### Expected Answer
Caches and TTLs avoid repeated lookups, cutting latency and DNS load for stable names. After a migration, stale cached records can keep sending clients to old addresses until TTLs expire or caches are flushed—symptoms look like intermittent or “random” connectivity to the wrong host while HTTP clients appear broken. Misconception: “DNS just maps names; caching doesn’t matter.” Decision: include live resolution results (`dig`/equivalent) and TTL awareness in post-change diagnosis; lower TTLs before planned cutovers when policy allows. Do not start by rewriting application retries alone.

### What the Interviewer Is Testing
DNS freshness vs efficiency.

### Common Weak Answer
“DNS just maps names; caching doesn’t matter.”

### Canonical Lesson
- ID: `ENG-06.03`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/03-DNS-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — Debugging

### Question
A client cannot reach an HTTPS API. How do you distinguish DNS failure, TCP connect failure, TLS failure, and HTTP application failure?

### Expected Answer
Isolate layers in order: resolve the name independently; test TCP reachability to host:port; inspect TLS handshake and certificate trust; then evaluate HTTP status and body. Each failing stage points to a different owner—wrong name, blocked port, cert/trust mismatch, or application error. “Network is down” is not a diagnosis. Misconception: only retrying the HTTP client library with no per-layer evidence. Decision: stop at the first broken layer and fix that; do not jump to payload or business-logic changes until the channel is proven. Production network ops runbooks are PROD territory.

### What the Interviewer Is Testing
Layered troubleshooting discipline.

### Common Weak Answer
Only retrying the HTTP client library with no evidence per layer.

### Canonical Lesson
- ID: `ENG-06.07` / `ENG-06.10`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/07-Request-Response-Lifecycle.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q5 — Definition

### Question
How do HTTP and HTTPS differ for an application engineer, without diving into deep cryptography?

### Expected Answer
Both carry HTTP methods, headers, status codes, and bodies; HTTPS wraps that exchange in TLS so data is encrypted and integrity-protected in transit and the server’s identity can be verified via certificates. Application semantics remain HTTP’s, but new failure modes appear: handshake failures, expired or untrusted certs, and hostname mismatches. Misconception: “HTTPS is a different API style than HTTP.” Decision: treat TLS errors as transport/trust problems, not as REST design issues; fix trust stores and certs before changing API contracts. Deep crypto design is out of ENG-06 scope.

### What the Interviewer Is Testing
Secure transport vs message protocol.

### Common Weak Answer
“HTTPS is a different API style than HTTP.”

### Canonical Lesson
- ID: `ENG-06.04` / `ENG-06.05`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/05-HTTPS-Fundamentals.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Comparison

### Question
Why isn’t every HTTP JSON endpoint automatically “RESTful”?

### Expected Answer
REST is a set of architectural constraints—resource-oriented identification, a uniform interface, stateless interactions, and related ideas—not merely “JSON over HTTP.” An endpoint can be RPC-style (`/doThing`) or ad hoc while still using GET/POST and JSON. Calling something REST requires resource modeling and constraint adherence, not transport plus payload format alone. Misconception: “if it uses GET/POST and JSON, it’s REST.” Decision: describe the API honestly (HTTP+JSON, RPC, or REST-ish) and design URLs and methods from resources when you claim REST; don’t inflate the label for interview polish.

### What the Interviewer Is Testing
REST vs generic HTTP API.

### Common Weak Answer
“If it uses GET/POST and JSON, it’s REST.”

### Canonical Lesson
- ID: `ENG-06.06` / `ENG-06.08`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/06-REST-Principles.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q7 — How

### Question
Trace a client request to a remote API at a high level: which stages should an engineer be able to name in order?

### Expected Answer
Resolve the name if a hostname is used; establish transport to address:port; complete a secure channel if HTTPS; send the HTTP request with headers and body; the server processes (including possible downstream calls); the response returns; the client deserializes. Latency and errors can accrue at any stage. Misconception: jumping from “URL” straight to business logic. Decision: when debugging, name the last successful stage and the first failing one—that scopes owners. Server-side dependency waits matter for latency attribution even when the edge accept is fast.

### What the Interviewer Is Testing
End-to-end lifecycle mental model.

### Common Weak Answer
Jumping straight from “URL” to “business logic” with no intermediate stages.

### Canonical Lesson
- ID: `ENG-06.07`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/07-Request-Response-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q8 — Why

### Question
Why should downstream dependencies be included when reasoning about request latency?

### Expected Answer
A service can accept a TCP connection and start HTTP handling quickly yet spend most of the client-visible time waiting on databases, other APIs, queues, or model providers. Observed latency is the sum of local work plus dependency waits along the critical path. Optimizing only the edge handler or blaming “the network RTT” misses where time actually goes. Misconception: assuming latency is only first-hop network delay. Decision: instrument or log per-dependency timings before rewriting serialization or adding retries; escalate to production tracing practices when the path crosses many services (PROD), after ENG-06’s lifecycle model is clear.

### What the Interviewer Is Testing
Distributed latency attribution.

### Common Weak Answer
Assuming latency is only network RTT to the first hop.

### Canonical Lesson
- ID: `ENG-06.07` / `ENG-06.10`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/07-Request-Response-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q9 — Trade-off

### Question
What trade-offs do serialization format choices create between services?

### Expected Answer
Formats trade human readability, payload size, parse/serialize CPU, schema strictness, and evolution/compatibility story. Verbose text (e.g., JSON) eases debugging and broad tooling; compact or binary formats can reduce bandwidth and CPU at the cost of opacity; schemaful contracts improve compatibility but add versioning burden. Choose from constraints—debuggability, throughput, ecosystem—not fashion. Misconception: “always use JSON because everyone knows it.” Decision: default to a widely supported text format unless measured size/CPU pressure and shared schema tooling justify binary; version payloads deliberately either way. No fabricated benchmark claims.

### What the Interviewer Is Testing
Serialization engineering judgment.

### Common Weak Answer
“Always use JSON because everyone knows it.”

### Canonical Lesson
- ID: `ENG-06.09`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/09-Serialization-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
TCP connectivity succeeds and HTTP returns 200, but the client still “fails” business-wise. What classes of issues remain, and what does that tell you about blaming “the network”?

### Expected Answer
Remaining failures include wrong or incomplete payloads, application errors encoded as HTTP 200, partial success semantics, authorization logic that returns “empty success,” or client deserialization mismatches. Mechanism-wise, TCP and HTTP status only prove the channel and envelope worked—not that the business contract was met. The transport path worked; ownership sits above the network layers. Misconception: restarting networks or load balancers first. Trade-off: treating every client “failure” as networking burns ops time while the real bug is schema or app logic. Decision: inspect response body/schema and application logs; treat “network” as cleared unless new evidence implicates a layer there. Hand off to domain/app debugging once connectivity and HTTP success are proven.

### What the Interviewer Is Testing
Connectivity ≠ application correctness.

### Common Weak Answer
Restarting networks/load balancers as the first step.

### Canonical Lesson
- ID: `ENG-06.10`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/10-Distributed-Communication-Basics.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Scenario

### Question
An LLM provider call times out intermittently from a backend. Which ENG-06 questions do you ask before escalating into model-quality debugging (LLM) or production incident process (PROD)?

### Expected Answer
Ask whether DNS/targets are stable, whether TCP/TLS succeed when timeouts occur, how client timeouts compare to provider expectations, whether request serialization/size is unusual, and whether retries amplify load (thundering herd). Characterize the failure as communication-path versus provider/application before touching prompts or models—timeouts can be local deadline, stall, or remote overload. Misconception: immediately swapping models or rewriting prompts. Boundary: model quality is LLM-owned; incident command is PROD—ENG-06 stops once the communication boundary is evidenced. Decision: capture timeout histograms and layer success rates, then escalate with that evidence rather than speculative GenAI changes.

### What the Interviewer Is Testing
Boundary-aware diagnosis without GenAI inflation.

### Common Weak Answer
Immediately swapping models or rewriting prompts.

### Canonical Lesson
- ID: `ENG-06.10` / `ENG-06.README`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/README.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q12 — Definition

### Question
What problem does networking solve for applications, and why do client–server communication and protocol layers matter at a basic level?

### Expected Answer
Networking lets independent systems exchange information so an application can reach remote services—databases, APIs, peers—without sharing a machine. Client–server roles separate initiation (client requests) from listening/response (server). Protocol layers separate concerns such as reachability, transport reliability, and application messages via encapsulation, so each layer can evolve without rewriting everything above. Running local code correctly is not the same as successfully communicating with another host. Misconception: “networking is just IP addresses and Wi-Fi.” Decision: when remote calls fail, reason layer by layer from addressing up to application messages rather than treating “the network” as a black box.

### What the Interviewer Is Testing
Networking purpose, client–server model, and layered protocols.

### Common Weak Answer
“Networking is just IP addresses and Wi-Fi.”

### Canonical Lesson
- ID: `ENG-06.01`
- Path: `docs/01-ENG/ENG-06-Networking-Fundamentals/01-Networking-Basics.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`
