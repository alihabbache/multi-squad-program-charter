# Multi-Squad Program Charter & Topology OS
> **Charter-as-Code (CaC), Boundary Topology Engine & Scope Creep Simulator for High-Scale Technical Initiatives.**

[![Live Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-2563eb?style=for-the-badge&logo=github&logoColor=white)](https://alihabbache.github.io/multi-squad-program-charter/)
[![Governance Validator](https://img.shields.io/badge/Governance-Validated-059669?style=for-the-badge&logo=githubactions&logoColor=white)](scripts/validate_charter.py)
[![Architecture Tier](https://img.shields.io/badge/Architecture-Tier--1%20Core-0284c7?style=for-the-badge)](charter-spec/master_charter_template.yaml)
[![Team Topologies](https://img.shields.io/badge/Topologies-Stream%20%7C%20Platform%20%7C%20Enabling-7c3aed?style=for-the-badge)](https://alihabbache.github.io/multi-squad-program-charter/)
[![UI Theme](https://img.shields.io/badge/Design-Modern%20Light%20%26%20Dark-d97706?style=for-the-badge)](https://alihabbache.github.io/multi-squad-program-charter/)
[![License: MIT](https://img.shields.io/badge/License-MIT-64748b?style=for-the-badge)](LICENSE)

---

## 1. Project Purpose & What This Solves

When multiple engineering squads (e.g., 5 squads of 40+ engineers) collaborate on a single platform, initiatives frequently stall—not due to individual code bugs, but due to organizational and architectural misalignment.

### The Problem: BEFORE vs. AFTER

| Dimension | BEFORE: Typical Multi-Squad Friction | AFTER: With Giraffe OS Alignment |
| :--- | :--- | :--- |
| **Code & Database Ownership** | Multiple squads write to the same database, causing race conditions and release deadlocks. | **Strict Single-Writer Isolation**: Every squad owns specific microservices and databases. |
| **Cross-Squad Dependencies** | Teams rely on verbal chats without explicit API contracts or guaranteed SLAs. | **Squad Interface Agreements (SIA)**: Formal contracts with target latencies and mandatory 30-day notice for breaking changes. |
| **Scope Management** | Unchecked stakeholder requests bypass guardrails, derailing core platform delivery. | **Enforced Non-Goals**: Out-of-scope additions are evaluated and rejected immediately before wasting engineering cycles. |
| **Deployment Cadence** | Coupled release trains where one blocked team delays all other squads. | **Autonomous Squad Releases**: Squads deploy independently via well-defined interface contracts. |

---

## 2. Interactive Command Center Preview

Open [`index.html`](index.html) directly in any modern browser to launch the Program Command Center.

```
+----------------------------------------------------------------------------------------+
| GIRAFFE OS  [Theme: Light / Dark]  [Governance: Validated]  [Export Charter]           |
+----------------------------------------------------------------------------------------+
| WHAT THIS SOLVES: Eliminating Multi-Squad Friction & Scope Creep                       |
|  |-- BEFORE: Shared DB Conflicts, Verbal Dependencies, Coupled Release Trains          |
|  \-- AFTER:  Strict Single-Writer Isolation, Formal SIAs, Autonomous Releases         |
+----------------------------------------------------------------------------------------+
|  [Checkout (Stream)] ----(SIA-01: gRPC Auth)----> [Payment Processing (Platform Core)] |
|         ^                                                    |                         |
|         | (SIA-06: 3DS Challenge)              (SIA-03: Kafka Cleared Event)           |
|         v                                                    v                         |
|  [Fraud & Risk (Enabling)]                         [Ledger Core (Platform Core)]       |
+----------------------------------------------------------------------------------------+
```

### Core Capabilities:
1. **Interactive Multi-Squad Canvas**: Real-time visualization of squad boundaries, database write permissions, and animated contract flows.
2. **Real-time Scope Creep Simulator**: Interactive testbed that evaluates change requests against Non-Goals, highlighting architectural conflicts and issuing Senior TPM verdicts.
3. **Squad Interface Agreement (SIA) Registry**: Filterable catalog of inter-squad APIs, protocols (gRPC, Kafka, JWKS), and schema inspection.
4. **Non-Goals Guardrail Center**: Formal anti-scope boundaries preventing unbudgeted technical debt.
5. **1-Click Executive Memo & DACI Export**: Formatted memorandum ready for instant print/PDF export.

---

## 3. System & Organizational Architecture

```mermaid
graph TD
    classDef stream fill:#f8fafc,stroke:#0284c7,stroke-width:2px,color:#0f172a;
    classDef platform fill:#f8fafc,stroke:#7c3aed,stroke-width:2px,color:#0f172a;
    classDef enabling fill:#f8fafc,stroke:#059669,stroke-width:2px,color:#0f172a;
    classDef client fill:#f1f5f9,stroke:#64748b,stroke-width:1px,color:#334155;

    Client[Merchant Client / Web & Mobile SDK]:::client

    subgraph "Stream-Aligned Squads"
        SQ_CHECKOUT["Squad: Checkout Experience<br/><b>STO: Sarah Jenkins (Staff PM)</b><br/><i>Domain: Cart Orchestration & UI</i>"]:::stream
    end

    subgraph "Platform Core Squads"
        SQ_PROCESSING["Squad: Payment Processing<br/><b>STO: Dmitri Kozlov (Principal TPM)</b><br/><i>Domain: PSP Router & PCI Vault</i>"]:::platform
        SQ_LEDGER["Squad: Ledger & Accounting<br/><b>STO: Amina Al-Mansoor (Senior TPM)</b><br/><i>Domain: Double-Entry Immutable Core</i>"]:::platform
        SQ_IDENTITY["Squad: Identity & Merchant Platform<br/><b>STO: Tariq Malik (Staff PM)</b><br/><i>Domain: IAM, JWKS & Webhooks</i>"]:::platform
    end

    subgraph "Enabling / Complex Subsystems"
        SQ_FRAUD["Squad: Fraud & Risk ML<br/><b>STO: Maya Lin (Senior TPM)</b><br/><i>Domain: Real-Time ML Scoring & 3DS</i>"]:::enabling
    end

    Client -->|HTTPS / JWKS| SQ_CHECKOUT
    SQ_CHECKOUT -->|SIA-01: gRPC Auth| SQ_PROCESSING
    SQ_PROCESSING -->|SIA-02: gRPC Risk| SQ_FRAUD
    SQ_PROCESSING -->|SIA-03: Kafka Cleared Event| SQ_LEDGER
    SQ_CHECKOUT -->|SIA-04: JWKS Verification| SQ_IDENTITY
    SQ_LEDGER -->|SIA-05: Settlement Event Stream| SQ_IDENTITY
    SQ_FRAUD -.->|SIA-06: 3DS Webhook Handshake| SQ_CHECKOUT
```

---

## 4. Repository Structure

```bash
multi-squad-program-charter/
├── index.html                           # Modern Standalone Interactive Command Center (Light/Dark)
├── README.md                            # Executive TPM Strategy & Architecture Documentation
│
├── charter-spec/                        # Structured Charter Specifications & Templates
│   ├── master_charter_template.yaml     # Machine-readable Master Charter Schema & Contract
│   ├── master_charter_template.md       # Enterprise Markdown Charter Template
│   └── squad_interface_agreement_template.md # Squad Interface Agreement (SIA) Spec
│
├── data/
│   └── global_payment_modernization.json # Realistic Multi-Squad Reference Dataset
│
└── scripts/
    └── validate_charter.py              # Automated CI Governance & Boundary Linter
```

---

## 5. Automated Governance Linter

Run the automated governance verification engine:

```bash
python3 scripts/validate_charter.py --data data/global_payment_modernization.json
```

---

## 6. Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/alihabbache/multi-squad-program-charter.git
   cd multi-squad-program-charter
   ```
2. **Run Governance Checks:**
   ```bash
   python3 scripts/validate_charter.py
   ```
3. **Open the Visual Hub:**
   * Double-click [`index.html`](index.html) in your file browser or run:
   ```bash
   open index.html
   ```

---
**Author:** Senior Technical Product Manager  
**License:** MIT
