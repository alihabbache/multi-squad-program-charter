# Squad Interface Agreement (SIA)
**Formal Dependency Contract Between Autonomous Engineering Squads**

---

### Contract Metadata
* **Contract Identifier:** `SIA-[Provider]-[Consumer]-[001]`
* **Provider Squad:** `[e.g., Payment Core Squad]` (Owner: `[Tech Lead Email]`)
* **Consumer Squad:** `[e.g., Checkout Experience Squad]` (Owner: `[Tech Lead Email]`)
* **Lifecycle Status:** `[Draft | Review | Active In-Prod | Deprecated]`
* **Effective Date:** `[YYYY-MM-DD]`
* **Contract Version:** `v1.2.0`

---

## 1. Interface Scope & Domain Encapsulation
### 1.1 Capability Provided
*Description of the exact technical capability, business logic, or data flow exposed by the Provider squad.*

### 1.2 Boundary Guardrails
* What this interface **DOES**:
  * Authenticates and routes idempotent payment requests.
  * Emits PCI-compliant tokenized event payloads.
* What this interface **DOES NOT DO**:
  * Does not store customer UI session parameters.
  * Does not execute direct ledger balance write operations.

---

## 2. Technical Interface Specifications
### 2.1 Communication Protocol
* [ ] Synchronous REST / OpenAPI 3.1
* [x] High-Throughput gRPC / Protocol Buffers (v3)
* [x] Event-Driven Kafka Stream (Avro / Protobuf Schema)
* [ ] GraphQL Federation Subgraph

### 2.2 Schema Repository & Schema Registry
* **Contract Spec Location:** `github.com/org/repo-contracts/proto/v2/payment_service.proto`
* **Schema Evolution Policy:** Backward compatibility strictly enforced via Buf / Protolint in CI.

---

## 3. Service Level Objectives (SLOs) & Commitments
| Performance Metric | Commitment (SLO) | Measurement Window | Fallback / Degradation Mode |
| :--- | :--- | :--- | :--- |
| **p99 Latency** | `< 120ms` | 5-minute rolling window | Cached response / Circuit breaker |
| **Availability** | `99.995% uptime` | Monthly | Dual-region auto-failover |
| **Throughput (Peak)** | `8,500 RPS` | Sustained for 2 hours | Rate limiting (HTTP 429) |
| **Error Budget Burn** | `< 0.005% 5xx rate` | Weekly review | Immediate Sev-2 page to on-call |

---

## 4. Change Management & Deprecation Policy
1. **Deprecation Notice Window:** Provider must give a minimum of **30 calendar days** prior to breaking changes.
2. **Dual-Run / Canary Requirement:** All breaking interface upgrades must run in parallel (v1 & v2 endpoints simultaneously active) for 14 days before v1 decommission.
3. **Emergency Fixes:** Security patches hotfixed within 4 hours; contract breaking changes prohibited in hotfixes without TPM emergency sign-off.

---

## 5. Signatures & Single-Threaded Owner Sign-off
* **Provider Squad Single-Threaded Owner:** `___________________________` Date: `__________`
* **Consumer Squad Single-Threaded Owner:** `___________________________` Date: `__________`
* **Lead Technical Product Manager:** `___________________________` Date: `__________`
