# AI Genius Blueprint™ Constitutional Taxonomy

| | |
|---|---|
| **Document ID** | AGB-TX-001 |
| **Version** | 1.0 |
| **Status** | Release Candidate |
| **Classification** | Normative Reference |
| **Date** | July 19, 2026 |
| **Author** | Keion D. Edwards, MBA — Founder and Chief Architect |
| **Governing Document** | Constitution V1.0 (AGB-CON-001) |

This taxonomy classifies every constitutional element of the Constitution into eight categories. References cite AGB-CON-001 as `Pt. [Roman], Art. [N]`.

---

## 1. Constitutional Offices

Roles with defined authority, prohibitions, failure states, and accountability.

| Name | Definition | Source Article | Dependencies |
|---|---|---|---|
| Principal | Origin of all legitimate authority; source of intent; ultimate approver of outcomes. | Pt. II, Art. 1 | Intent Contract; Escalation; Reviewer (verified outcomes) |
| Service | Interpretive and coordinating intelligence; creates the Service Execution Plan and Task Contracts. | Pt. II, Art. 2 | Active Intent Contract; Guardian gates; Tasks |
| Task | Smallest enforceable unit of authority; performs one bounded action under a Task Contract. | Pt. II, Art. 3 | Task Contract; Service authorization; Guardian approval (gated) |
| Guardian | Evaluator of constitutional permission before consequence; renders approve / approve with conditions / reject / escalate. | Pt. II, Art. 4 | Guardian gates; policy engine; Escalation |
| Reviewer | Independent verifier of outcomes against criteria and evidence. | Pt. II, Art. 5 | Evidence packages; success criteria; Guardian decision records |
| Memory | Keeper of the complete institutional record, provenance, and learning substrate. | Pt. II, Art. 6 | All constitutional artifacts; access model; retention policy |
| Escalation | Governed path for unresolved uncertainty; routes, tracks deadlines, enforces fallbacks — never decides. | Pt. II, Art. 7 | Escalation triggers; routing hierarchy; Escalation Packet |

## 2. Constitutional Artifacts

Documents, contracts, records, and schemas.

| Name | Definition | Source Article | Dependencies |
|---|---|---|---|
| Intent Contract | Converts expressed intent into an authorized, bounded, verifiable mandate; twelve constitutional sections. | Pt. III, Art. 2, 12 | Principal identity; authority basis; Architect's Codex |
| Service Execution Plan | Authoritative bridge from Intent Contract to Task Contracts; interpretation, scope, capabilities, workstreams, tasks, dependencies, sequencing, risk, gates, rollback, resources, monitoring, evidence, review, communication. | Pt. IV, Art. 2, 38 | Active Intent Contract |
| Task Contract | Authorizes one bounded action; fourteen core sections. | Pt. V, Art. 4, 22 | Service Execution Plan; Intent Contract |
| Interpretation Record | The Service's formal interpretation of intent with assumptions and unresolved questions. | Pt. IV, Art. 4 | Intent Contract |
| Capability Map | Catalog of required capabilities, executors, tool dependencies, risk, outputs. | Pt. IV, Art. 7 | Interpretation Record |
| Capacity Plan | Model of available and reserved capacity, including review/rollback/escalation reserves. | Pt. IV, Art. 27 | Service Execution Plan |
| Dependency Contract | Formal record of an inter-Task dependency, its type, required state, and failure behavior. | Pt. IV, Art. 14 | Service Execution Plan |
| Guardian Gate Record | Record of a gate: type, trigger, guardian, decision, conditions, expiry. | Pt. IV, Art. 23 | Service Execution Plan; Guardian |
| Guardian Decision Record | Mandatory record of every Guardian decision with rationale, risk assessment, and references. | Pt. VII, Art. 3 | Guardian gate; policy engine |
| Review Record | Mandatory record of every review: criteria, evidence assessment, decision, corrections. | Pt. VIII, Art. 6 | Evidence package; governing contracts |
| Evidence Package | Complete set of outputs, tool call records, timestamps, confidence values, and disclosures submitted for review. | Pt. VI, Art. 4; Pt. VIII, Art. 4 | Task execution; audit requirements |
| Escalation Packet | Context, question, options, recommendation, urgency, interim action, routing, deadline, fallback. | Pt. X, Art. 2 | Escalation trigger |
| Exception Record | Classification and handling record of an operational exception. | Pt. X, Art. 6 | Exception categories |
| Recovery Record | Full record of a constitutional recovery from disruption to verified resumption. | Pt. X, Art. 7 | Containment; Guardian review |
| Emergency Authority Schema | Pre-defined holder, triggers, permitted/prohibited actions, duration, reporting, retrospective review. | Pt. X, Art. 8 | Governing contracts |
| Post-Incident Analysis Record | Timeline, root cause, response evaluation, impact, governance gaps, recommendations. | Pt. X, Art. 9 | Recovery Record; Memory |
| Amendment Record | Record of every contract change with prior version, changed fields, reason, authorizer. | Pt. III, Art. 9; Pt. V, Art. 16 | Governing contract; amendment authority |
| Handoff Record | Record of an object transfer between roles with acknowledgment tracking. | Pt. VI, Art. 15 | Custody model |
| Acknowledgment Record | Confirmation of receipt of object, state, and evidence. | Pt. VI, Art. 6 | Handoff Record |
| Suspension Record | Reason, authority, affected work, and resolution conditions of a suspension. | Pt. VI, Art. 8 | Suspension authority |
| Provenance Record | Trace of a claim's sources, derivation, confidence, assumptions, limitations. | Pt. IX, Art. 2 | Trust levels; Memory |
| Memory Access Record | Log of every access to institutional memory. | Pt. IX, Art. 4 | Access model |
| Retention Policy | Governed retention period and destruction authorization per record type. | Pt. IX, Art. 6 | Memory; regulation |
| State Machine Schema | The complete machine-readable state and transition definition. | Pt. VI, Art. 14 | Universal state model |
| Timeout Policy | Maximum durations per non-terminal state and the timeout action. | Pt. VI, Art. 12 | State machine |
| Scope Traceability Record | Mapping of each Task to an authorized objective or success criterion. | Pt. IV, Art. 31 | Intent Contract; Service Execution Plan |
| Risk Assessment / Risk Score | Multi-dimension risk evaluation and optional weighted score. | Pt. IV, Art. 20 | Risk tiers |
| Delegation Record | Principal output recording formal delegation of authority. | Pt. II, Art. 1 | Principal; authority basis |
| Role Assignment Record | The assignment of an executor to a Task within the plan (`assigned_executor_id`, executor type). | Pt. IV, Art. 28, 38; Pt. V, Art. 22 | Executor assignment; segregation of duties |

## 3. Constitutional States

Status values for contracts, plans, and tasks (universal state model plus object-specific states).

| Name | Definition | Source Article | Dependencies |
|---|---|---|---|
| Draft | Being defined; non-executable. | Pt. VI, Art. 1 | — |
| Clarifying | Requires additional information before validation. | Pt. VI, Art. 1 | Clarification rules |
| Validating | Being checked for completeness and constitutional compliance. | Pt. VI, Art. 1 | Validation rules |
| Authority Pending | (Intent Contract) Principal identity or authority unverified. | Pt. III, Art. 3 | Authority verification |
| Awaiting Authorization | Validated; awaiting confirmation of authority. | Pt. VI, Art. 1 | Authorizing role |
| Awaiting Guardian / Guardian Review | Guardian review pending. | Pt. VI, Art. 1; Pt. III, Art. 3 | Guardian gate |
| Authorized | Approved; execution may begin when entry conditions are met. | Pt. VI, Art. 1 | Entry conditions |
| Ready | (Task) All entry conditions satisfied. | Pt. V, Art. 5 | Task entry conditions |
| Active / Executing | Governing live execution / actively performing the permitted action. | Pt. VI, Art. 1; Pt. V, Art. 5 | Authorized state |
| Paused | Temporary hold retaining authority. | Pt. VI, Art. 1, 7 | Pause authority |
| Suspended | Governance hold requiring explicit reauthorization. | Pt. VI, Art. 1, 8 | Suspension authority |
| Escalated | Unresolved question routed upward; interim behavior applies. | Pt. VI, Art. 1, 11 | Escalation Packet |
| Blocked | (Task) Cannot proceed due to unmet condition or dependency. | Pt. V, Art. 5 | Dependencies |
| Awaiting Review | Evidence submitted for independent verification. | Pt. VI, Art. 1 | Evidence package |
| Verified | Reviewer confirmed the governing criteria are satisfied. | Pt. VI, Art. 1 | Review Record |
| Completed | Finished, accepted, closed. Terminal. | Pt. VI, Art. 1 | Acceptance record |
| Amended | (Intent Contract) A new version has replaced the prior contract. | Pt. III, Art. 3 | Amendment Record |
| Failed | Unrecoverable error. Terminal. | Pt. VI, Art. 1 | Failure classification |
| Rejected | Guardian or Reviewer rejected the work. Terminal. | Pt. VI, Art. 1 | Decision records |
| Timed Out | (Task) Exceeded execution window. | Pt. V, Art. 5 | Operational limits |
| Cancelled | Terminated before completion by an authorized actor. Terminal. | Pt. VI, Art. 1, 9 | Cancellation authority |
| Revoked | Mandate permanently withdrawn. Terminal. | Pt. VI, Art. 1 | Revocation authority |
| Expired | Exceeded valid operating window. Terminal. | Pt. VI, Art. 1 | Lifecycle controls |
| Rolled Back | External effects restored. Terminal. | Pt. VI, Art. 1, 10 | Rollback plan |
| Archived | Preserved for audit and learning; authorizes nothing. Terminal. | Pt. VI, Art. 1, 13 | Memory |
| Proposed | (Task) Defined but not validated. | Pt. V, Art. 5 | Task Contract |

## 4. Constitutional Events

Transitions, approvals, rejections, and escalations.

| Name | Definition | Source Article | Dependencies |
|---|---|---|---|
| State Transition | Authorized, evidence-backed movement between states. | Pt. VI, Art. 2, 4 | Transition authority; evidence |
| Authorization Decision | Principal/designated authority approves an object (Awaiting Authorization → Authorized). | Pt. VI, Art. 3 | Authorizing role |
| Guardian Approval | Guardian decision permitting execution, with or without conditions. | Pt. VII, Art. 2 | Guardian Decision Record |
| Guardian Rejection | Guardian decision prohibiting execution, with rationale. | Pt. VII, Art. 2 | Guardian Decision Record |
| Guardian Approval Expiration | Automatic invalidation of an approval at its expiry or upon material change. | Pt. VII, Art. 9 | Gate record |
| Review Acceptance | Reviewer accepts (optionally with observations). | Pt. VIII, Art. 5 | Review Record |
| Return for Correction | Reviewer returns work with specific deficiencies for bounded rework. | Pt. VIII, Art. 5, 10 | Review Record |
| Review Rejection | Reviewer rejects fundamentally deficient or violating work. | Pt. VIII, Art. 5 | Review Record; Escalation |
| Escalation Trigger | Condition commanding escalation (10 defined triggers). | Pt. X, Art. 1 | Escalation Packet |
| Escalation Resolution | The receiving authority's decision closing an escalation. | Pt. X, Art. 2 | Escalation Packet |
| Fallback Execution | Pre-authorized action on deadline expiry, recorded as a governance event. | Pt. X, Art. 5 | Escalation rules |
| Handoff / Acknowledgment | Custody transfer and its confirmation. | Pt. VI, Art. 5, 6 | Handoff Record |
| Pause / Resume | Temporary halt and re-verified resumption. | Pt. VI, Art. 7 | Pause authority |
| Suspension / Reauthorization | Governance hold and its explicit lifting. | Pt. VI, Art. 8 | Suspension Record |
| Cancellation | Authorized termination before completion. | Pt. VI, Art. 9 | Cancellation authority |
| Revocation | Permanent withdrawal of mandate; immediate end of authority. | Pt. III, Art. 10; Pt. V, Art. 17 | Revocation authority |
| Amendment | Governed change to an active contract. | Pt. III, Art. 9; Pt. V, Art. 16 | Amendment Record |
| Rollback | Authorized, verified restoration of prior external state. | Pt. VI, Art. 10 | Rollback plan |
| Compensation | Governed response to an irreversible consequence. | Pt. IV, Art. 25 | Rollback architecture |
| Timeout Alert | Notice that a non-terminal state exceeded its maximum duration. | Pt. VI, Art. 12 | Timeout policy |
| Disruption Detection | Recognition of a state where normal governance cannot operate. | Pt. X, Art. 7 | Recovery process |
| Emergency Action | Minimum necessary action under pre-defined emergency authority. | Pt. X, Art. 8 | Emergency Authority; retrospective review |
| Archival | Transition of a terminal object into the permanent record. | Pt. VI, Art. 13 | Memory |

## 5. Constitutional Authorities

Types of authority and authority-holding constructs.

| Name | Definition | Source Article | Dependencies |
|---|---|---|---|
| Owner Authority | Authority from ownership of the affected resource or system. | Pt. III, Art. 2 §3 | Authority basis |
| Executive Authority | Authority from organizational executive position. | Pt. III, Art. 2 §3 | Authority basis |
| Delegated Authority | Authority delegated by another authority holder; accountability is never delegated. | Pt. III, Art. 2 §3; Pt. I, Art. 2 §5 | Delegation record |
| Contractual Authority | Authority from a contractual right. | Pt. III, Art. 2 §3 | Authority basis |
| Operational Authority | Authority from assigned operational responsibility. | Pt. III, Art. 2 §3 | Authority basis |
| Legal Authority | Authority from legal mandate. | Pt. III, Art. 2 §3 | Authority basis |
| Custodial Authority | Authority from custody of the affected resource or data. | Pt. III, Art. 2 §3 | Authority basis |
| Consent-Based Authority | Authority from explicit consent of the affected party. | Pt. III, Art. 2 §3 | Authority basis |
| Amendment / Suspension / Revocation / Cancellation / Rollback Authority | Role designations in lifecycle controls empowered to perform the named lifecycle action. | Pt. III, Art. 2 §12; Pt. VI | Lifecycle controls |
| Emergency Authority | Pre-defined, narrow, expiring authority for imminent-harm response. | Pt. X, Art. 8 | Retrospective review |
| Designated Authority | A non-Principal actor empowered to authorize (per the state machine). | Pt. VI, Art. 3 | Delegation |

## 6. Constitutional Processes

Named governed processes defined in the Constitution.

| Name | Definition | Source Article | Dependencies |
|---|---|---|---|
| Execution Lifecycle | The eleven-stage process from intent expression to return to the Principal. | Pt. I, Art. 4 | All roles |
| Intent Clarification | Targeted resolution of missing material elements of intent. | Pt. III, Art. 4 | Service; Principal |
| Authority Verification | Proportional confirmation of identity and authority. | Pt. III, Art. 5 | Verification methods |
| Contract Validation | The mandatory pre-activation test suites for contracts. | Pt. III, Art. 13; Pt. V, Art. 18 | Validation rules |
| Service Decomposition | Transformation of a mandate into a governed system of work. | Pt. IV | Interpretation; capability discovery |
| Capability Discovery & Selection | Identifying and choosing capabilities by necessity. | Pt. IV, Art. 5–6 | Capability Map |
| Sequencing & Progressive Commitment | Ordering work so risk and irreversibility come late. | Pt. IV, Art. 15 | Dependency graph |
| Guardian Gate Review | Evaluation of permission at defined gates. | Pt. VII, Art. 1–4 | Gate records |
| Independent Review | Verification of outcomes against criteria and evidence at Task, Service, and Principal levels. | Pt. VIII | Review Records |
| Rework Cycle | Bounded correction of returned work. | Pt. VIII, Art. 10 | Review Record |
| Escalation Process | Trigger → Packet → Routing → Interim behavior → Resolution or Fallback. | Pt. X, Art. 1–5 | Escalation rules |
| Exception Handling | Classification and governed handling of operational exceptions. | Pt. X, Art. 6 | Exception Record |
| Constitutional Recovery | Containment → Assessment → Authority → Plan → Guardian review → Execution → Verification → Resumption → Memory. | Pt. X, Art. 7 | Recovery Record |
| Post-Incident Analysis | Mandatory retrospective after significant disruption. | Pt. X, Art. 9 | Recovery Record |
| Institutional Learning Process | Records → Pattern analysis → Candidate improvement → Guardian review → Approved change → Monitoring → Memory. | Pt. IX, Art. 5 | Learning constraints |
| Amendment Process | Governed change with version preservation and optional execution pause. | Pt. III, Art. 9 | Amendment Record |
| Retention & Archival | Governed record retention and destruction. | Pt. IX, Art. 6 | Retention policy |
| Custody & Handoff | Explicit, acknowledged transfer of responsibility. | Pt. VI, Art. 5–6 | Handoff Record |

> [Editorial Note: The process names "CCR," "AGPM," and "SDL" referenced in the program's production brief do not appear in the source material for Volume I and are therefore not defined in this taxonomy. They are reserved for a future workstream.]

## 7. Constitutional Principles

Named doctrines and rules.

| Name | Definition | Source Article | Dependencies |
|---|---|---|---|
| The Architect's Codex | The ten inviolable supreme principles. | Pt. I, Art. 10 | — |
| Foundational Premise | Human intent is the sole legitimate source of authority for consequential machine action. | Pt. I, Art. 2 | Codex Principle 1 |
| Principle of Proportional Governance | Governance rigor must rise with the consequence of error. | Pt. I, Art. 6 | Risk tiers |
| The Eight Foundational Boundaries | Authority, Scope, Consequence, Reversibility, Transparency, Separation, Escalation, Memory. | Pt. I, Art. 5 | Codex |
| Principle of Minimum Sufficient Capability | Use no more intelligence, authority, data, or power than the mission requires. | Pt. IV, Art. 6 | Capability selection |
| Principle of Progressive Commitment | Commit resources and authority gradually as confidence, evidence, and approval increase. | Pt. IV, Art. 15 | Sequencing |
| Principle of Faithful Interpretation | Interpretation must preserve objective, boundary, constraint, and success fidelity. | Pt. IV, Art. 3 | Interpretation Record |
| Principle of Single Bounded Purpose | Every Task should have one primary purpose. | Pt. V, Art. 3 | Decomposition tests |
| Principle of Atomic Governance | The smaller and clearer the unit, the easier it is to govern, verify, and correct. | Pt. V, Art. 3 | Task Contract |
| Principle of Negative Scope | The contract must define what is excluded; excluded scope is constitutionally protected. | Pt. III, Art. 7 | Authorized scope |
| Narrowing Authority Law | Authority must become narrower as intelligence approaches execution. | Pt. V, Preamble | Authority envelope |
| Segregation of Duties | Authorize, execute, and verify must be separated for critical actions. | Pt. IV, Art. 29 | Separation Boundary |
| Constitutional Rules (per Part) | The rule sets closing Parts I–X (10–15 rules each). | Pt. I, Art. 13; Pt. II, Art. 9; Pt. III, Art. 16; Pt. IV, Art. 41; Pt. V, Art. 24; Pt. VI, Art. 16; Pt. VII, Art. 11; Pt. VIII, Art. 11; Pt. IX, Art. 9; Pt. X, Art. 11 | Codex |

## 8. Governance Bodies

| Name | Definition | Source Article | Dependencies |
|---|---|---|---|
| Governing Body / Institutional Authority | The authority above the Principal in the escalation hierarchy. | Pt. X, Art. 3 | Escalation routing |
| Constitutional Council | Authority for policy uncertainty beyond Guardian jurisdiction. | Pt. X, Art. 3 | Guardian; Policy Authority |
| Policy Authority | Authority for policy interpretation beyond the Guardian. | Pt. X, Art. 3 | Policy engine |
| PMO | Office named as an archival-transition authority. | Pt. VI, Art. 3 | Memory |

> [Editorial Note: The broader institutional architecture (Foundation, Council, Institute, Boards) referenced in the program's planning discussions is a separate workstream and is not defined in the Volume I source material. Only bodies actually named in the Constitution are listed here.]

---

*The AI Genius Blueprint™ is the intellectual property of Keion D. Edwards, MBA — Founder and Chief Architect.*
