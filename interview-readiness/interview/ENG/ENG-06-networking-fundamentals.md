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
An IP address identifies a host on a network; a port identifies an application endpoint on that host; a socket is the combination used as a communication endpoint. Clients need the destination host and the process/service port to form a usable endpoint—knowing “the server’s IP” alone does not specify which service.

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
Choose UDP when low overhead and datagram semantics matter more than transport-level reliability/ordering (e.g., some real-time/streaming cases where the app handles loss). Inappropriate when correctness requires reliable, ordered delivery and the application cannot economically reinvent those guarantees—TCP’s state/overhead is then justified.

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
Caches/TTL reduce repeated lookups, but stale records can send clients to old addresses after migrations until TTL expires or caches refresh. Symptoms look like “random” connectivity to wrong hosts. Diagnosis must include resolution results, not only HTTP status.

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
Check name resolution separately; then TCP reachability to host:port; then TLS handshake/certificate trust; then HTTP status/body. Each stage failing points to a different boundary. “Network is down” is not a diagnosis.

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
Both exchange HTTP messages; HTTPS wraps the channel in TLS so data is encrypted/authenticated in transit and identity of the server can be verified via certificates. Application methods/status semantics remain HTTP’s, but handshake/trust failures become new failure modes.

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
REST is a set of architectural constraints (resources, uniform interface, statelessness, etc.). Exposing JSON over HTTP can be RPC-style or ad hoc without resource modeling. Calling something REST requires more than transport+payload format.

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
Resolve name (if used) → establish transport to address:port → secure channel if HTTPS → send HTTP request with headers/body → server processes → response returns → client deserializes. Latency/errors can accrue at any stage, including downstream dependencies on the server side.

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
A service may accept a connection quickly yet spend most of the time waiting on databases, other APIs, or model providers. Client-observed latency includes those dependency waits. Optimizing only the edge HTTP handler misses the real critical path.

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
Formats trade human readability, payload size, parsing cost, schema strictness, and compatibility. Verbose text helps debugging; compact/binary may cut cost/latency; schemaful formats improve compatibility but add evolution burden. Choose from constraints, not fashion.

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
Remaining issues include wrong payload/schema, application-level error encoded as 200, partial success, authz logic, or incorrect deserialization. The transport path worked; the failure is above the network. “Network” is the wrong owner unless evidence points to a layer there.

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
Verify DNS/target stability, TCP/TLS success rates, timeouts vs provider SLA, serialization of requests, and whether retries amplify load. Establish whether the failure is communication-path vs provider/application. Model output quality (LLM) and ops runbooks (PROD) come after the communication boundary is characterized.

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
Networking lets independent systems exchange information so an application can reach remote services (databases, APIs, peers) without sharing a machine. Client–server describes roles: a client initiates requests; a server listens and responds. Protocol layers separate concerns (reachability, transport reliability, application messages) via encapsulation so each layer can evolve without rewriting everything above. Running local code correctly is not the same as successfully communicating with another host.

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
