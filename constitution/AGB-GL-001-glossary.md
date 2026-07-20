# AI Genius Blueprint™ Glossary

| | |
|---|---|
| **Document ID** | AGB-GL-001 |
| **Version** | 1.0 |
| **Status** | Release Candidate |
| **Classification** | Normative Reference |
| **Date** | July 19, 2026 |
| **Author** | Keion D. Edwards, MBA — Founder and Chief Architect |
| **Governing Document** | Constitution V1.0 (AGB-CON-001) |

All references cite the Constitution: `Pt.` = Part, `Art.` = Article, `§` = Section. Entry format: **Term** — Definition. *Context* | *First Appearance* | *Related Terms*.

---

## A

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Acceptance Record | Evidence accompanying the Verified → Completed transition documenting the Principal's or Service's acceptance of a verified outcome. | State transitions | Pt. VI, Art. 14 | Verified, Completed, Review Record |
| Accepted | Review decision: the output satisfies all governing criteria and the evidence supports the claimed result. | Review decisions | Pt. VIII, Art. 5 | Accepted with Observations, Rejected (Review) |
| Accepted with Observations | Review decision: criteria are satisfied but the Reviewer records minor discrepancies, uncertainties, or recommendations. | Review decisions | Pt. VIII, Art. 5 | Accepted, Review Record |
| Access Control | Memory integrity requirement that records be accessible only to actors with appropriate authorization. | Memory governance | Pt. IX, Art. 3 | Memory Access Record, Confidentiality Failure |
| Access Failure | Failure state in which authorized requests for institutional records cannot be fulfilled in reasonable time. | Memory failure states | Pt. II, Art. 6 | Memory, Availability |
| Accountability Failure | Principal failure state: work is authorized without the Principal accepting accountability for the outcome. | Principal failure states | Pt. II, Art. 1 | Principal, Authority Failure |
| Accountability Memory | Memory capability enabling any action to be traced back to its origin, authority, execution, and outcome. | Memory architecture | Pt. IX, Preamble | Provenance, Institutional Learning |
| Acknowledgment | Confirmation by a receiving role of receipt of a constitutional object, its state, and accompanying evidence. | Handoff protocol | Pt. II, Art. 8 | Handoff, Acknowledgment Record, Custody |
| Acknowledgment Protocol | The rule set requiring every handoff between roles to be acknowledged within a defined time window. | Handoff governance | Pt. VI, Art. 6 | Handoff Record, Orphaned Work |
| Acknowledgment Record | The structured record documenting a handoff acknowledgment (object, roles, state, timestamp). | Constitutional artifacts | Pt. VI, Art. 6 | Handoff Record |
| Action | Constitutional object: the work performed by the system in response to authorized intent. | Four constitutional objects | Pt. I, Art. 3 | Intent, Authority, Outcome |
| Action Scope | Scope dimension defining what operations may be performed. | Scope architecture | Pt. III, Art. 6 | Subject Scope, Data Scope |
| Active | State in which a constitutional object is currently governing live execution. | Universal state model | Pt. III, Art. 3 | Authorized, Paused, Suspended |
| Amended | Intent Contract state indicating a new version has replaced or modified the prior contract. | Contract lifecycle | Pt. III, Art. 3 | Amendment, Amendment Record |
| Amendment | A governed, authorized change to an active contract that preserves version history. | Contract lifecycle | Pt. III, Art. 9 | Amendment Record, Task Contract Amendment |
| Amendment Authority | The role(s) authorized by lifecycle controls to amend a governing contract. | Lifecycle controls | Pt. III, Art. 2 §12 | Revocation Authority, Suspension Authority |
| Amendment Record | The record of every contract change: amendment ID, prior version, changed fields, reason, authorizing role, effective time, affected work. | Constitutional artifacts | Pt. III, Art. 9 | Amendment, Memory |
| Approval Gate | An Intent Contract provision defining which actions require approval, by whom, and with what expiration. | Intent Contract anatomy | Pt. III, Art. 2 §10 | Guardian Gate, Approval Type |
| Approved | Guardian decision: the proposed action is constitutionally permitted and execution may proceed. | Guardian decisions | Pt. I, Art. 4 | Approved with Conditions, Rejected (Guardian) |
| Approved with Conditions | Guardian decision permitting an action subject to specified conditions that must be satisfied before execution. | Guardian decisions | Pt. I, Art. 4 | Approved, Guardian Decision Record |
| Archived | Terminal state in which an object is preserved for audit and learning but cannot authorize new action. | Universal state model | Pt. III, Art. 3 | Archival, Terminal State |
| Archival | The governed preservation of a closed constitutional object for institutional learning and audit. | Lifecycle controls | Pt. VI, Art. 13 | Archived, Retention Policy |
| Assessment Failure | Guardian failure state: insufficient information to evaluate a request. | Guardian failure states | Pt. II, Art. 4 | Guardian, Evidence Failure |
| Assignment Failure | Service failure state: an executor lacks competence, permission, or availability. | Service failure states | Pt. IV, Art. 40 | Executor Assignment |
| Atomic Governance, Principle of | The smaller and clearer the executable unit, the easier it is to govern, verify, and correct. | Task design principles | Pt. V, Art. 3 | Single Bounded Purpose, Task |
| Atomic Work Unit | A declared group of related Tasks that is either completed entirely or restored to its prior state. | Service decomposition | Pt. IV, Art. 18 | Rollback, Workstream |
| Audit Requirements | Task Contract section defining what must be logged (inputs, tool calls, outputs, confidence, exceptions) and retention. | Task Contract anatomy | Pt. V, Art. 22 | Evidence, Retention Policy |
| Authority | Constitutional object: the legitimate right to direct action, distinct from capability. | Four constitutional objects | Pt. I, Art. 3 | Authority Basis, Capability |
| Authority Basis | Intent Contract section stating why the Principal may authorize the work (owner, executive, delegated, contractual, operational, legal, custodial, or consent-based). | Intent Contract anatomy | Pt. III, Art. 2 §3 | Authority Types, Principal Identity |
| Authority Boundary | Foundational boundary: no action without traceable authority. | Foundational boundaries | Pt. I, Art. 5 | Scope Boundary, Authority Chain |
| Authority Chain | The unbroken chain of authorization connecting every action to a recognized Principal. | Authority model | Pt. I, Art. 5 | Authority Boundary, Provenance Chain |
| Authority Envelope | The five-boundary container (objective, data, tool, consequence, time) inside which every Task operates. | Task execution | Pt. V, Art. 8 | Task Contract, Boundary Failure |
| Authority Failure | Principal failure state: legitimate authority for the requested work cannot be established. | Principal failure states | Pt. II, Art. 1 | Authority Pending, Permission Failure |
| Authority Pending | Intent Contract state: the Principal's identity or authority has not been verified. | Contract lifecycle | Pt. III, Art. 3 | Authority Verification, Draft |
| Authority Source | Task Contract section identifying the exact authority under which the Task acts. | Task Contract anatomy | Pt. V, Art. 4 §3 | Authority Chain, Task Contract |
| Authority Verification | The proportional process of confirming a Principal's identity and authority before activation. | Intent governance | Pt. I, Art. 6 | Proportional Governance, Verification Method |
| Authority Types | The recognized categories of authority basis: owner, executive, delegated, contractual, operational, legal, custodial, consent-based. | Authority model | Pt. III, Art. 2 §3 | Authority Basis |
| Authorized | State: the object has been approved; execution may begin when entry conditions are satisfied. | Universal state model | Pt. III, Art. 3 | Active, Awaiting Guardian |
| Authorized Scope | The contract section explicitly defining what the Matrix may touch (subjects, systems, data, actions, environments, time). | Intent Contract anatomy | Pt. III, Art. 2 §5 | Negative Scope, Scope Boundary |
| Awaiting Authorization | State: the object has been validated but required authority has not yet confirmed permission. | Universal state model | Pt. V, Art. 5 | Authorized, Validating |
| Awaiting Guardian | State: the object requires a Guardian review before it may advance. | Universal state model | Pt. V, Art. 5 | Guardian Gate, Authorized |
| Awaiting Review | State: execution is complete and evidence has been submitted for independent verification. | Universal state model | Pt. V, Art. 5 | Verified, Evidence Package |

## B

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Block | Interim escalation behavior: all execution halts immediately until the authority responds. | Escalation interim behavior | Pt. III, Art. 2 §11 | Contain, Pause, Interim Action |
| Blocked | Task exception state: execution cannot proceed because a required condition or dependency is unsatisfied. | Task status model | Pt. V, Art. 5 | Dependency Failure, Paused |
| Boundary Failure | Task failure state: execution would exceed scope, authority, risk, or consequence limits. | Task failure states | Pt. II, Art. 3 | Authority Envelope, Stop Condition |
| Bounded Execution | Lifecycle stage in which a Task performs its authorized action within contract boundaries. | Execution lifecycle | Pt. I, Art. 4 §6 | Task Contract, Authority Envelope |

## C

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Cancellation | Governed termination of work before completion, not necessarily indicating governance failure. | State architecture | Pt. VI, Art. 9 | Cancelled, Revocation |
| Cancelled | Terminal state: work was terminated before completion by an authorized actor. | Universal state model | Pt. V, Art. 5 | Cancellation, Revoked |
| Capability | A governed function that can contribute to a mission (retrieval, classification, planning, writing, validation, etc.); distinct from authority. | Service decomposition | Pt. I, Art. 3 | Capability Map, Minimum Sufficient Capability |
| Capability Discovery | The Service process of identifying which capabilities a mission requires. | Service decomposition | Pt. IV, Art. 5 | Capability Map, Capability Selection Rules |
| Capability Failure | Service failure state: a necessary capability is unavailable or unauthorized. | Service failure states | Pt. IV, Art. 40 | Capability, Permission Failure |
| Capability Map | Service artifact cataloging required capabilities, their executors, tool dependencies, risk levels, and outputs. | Constitutional artifacts | Pt. IV, Art. 7 | Service Execution Plan |
| Capability Selection Rules | Rules requiring capabilities to be chosen by necessity, authorization, and reviewability — not availability. | Service decomposition | Pt. IV, Art. 6 | Minimum Sufficient Capability |
| Capacity Exception | Exception category: resource limits are reached (time, budget, API calls, tokens). | Exception management | Pt. X, Art. 6 | Operational Limits, Resource Allocation |
| Capacity Plan | Service artifact modeling available and reserved capacity, including reserves for review, rollback, and escalation. | Service planning | Pt. IV, Art. 27 | Resource Allocation |
| Change Detection | The Service duty to continuously detect material change during execution and respond through governed paths. | Service monitoring | Pt. IV, Art. 32 | Material Change, Stop Condition |
| Clarification | Targeted questioning by the Service to obtain missing material elements of intent. | Intent governance | Pt. III, Art. 4 | Clarifying, Clarity Failure |
| Clarifying | State: the object requires additional information from the Principal or another authority before validation. | Universal state model | Pt. III, Art. 3 | Clarification, Draft |
| Clarity Failure | Principal failure state: intent cannot be made sufficiently clear to create a governable contract. | Principal failure states | Pt. II, Art. 1 | Clarification, Interpretation Failure |
| Codex Alignment | The declared correspondence between a constitutional role and the Codex principle(s) it embodies. | Role definitions | Pt. II, Art. 1 | Architect's Codex |
| Communication Gate | Gate type approving external messaging or publication. | Guardian gates | Pt. IV, Art. 22 | Release Gate, Communication Plan |
| Communication Plan | Service plan section governing all mission-generated communication and separating drafting from sending. | Service planning | Pt. IV, Art. 37 | Communication Gate, Draft (Mode) |
| Compensation Action | A governed response to an irreversible consequence where technical rollback is impossible (correction, refund, remediation, notification). | Rollback architecture | Pt. I, Art. 7 | Rollback, Irreversibility |
| Completed | Terminal state: work is finished, the outcome accepted, and the object closed. | Universal state model | Pt. III, Art. 3 | Verified, Archived |
| Completeness Failure | Memory failure state: significant actions, decisions, or outcomes are unrecorded. | Memory failure states | Pt. II, Art. 6 | Memory Integrity |
| Completion Condition | Lifecycle control defining when a contract's work is considered complete. | Lifecycle controls | Pt. III, Art. 12 (schema) | Expiration, Success Criteria |
| Completion Failure | Service failure state: success is declared without satisfying Principal-level criteria. | Service failure states | Pt. IV, Art. 40 | Principal Success |
| Completion Test | Task Contract section defining how the Task determines its work is ready for review. | Task Contract anatomy | Pt. I, Art. 4 §4 | Validation Failure, Ready for Review |
| Concurrency Controls | Controls (locks, version checks, merge rules, duplicate prevention) required where parallel Tasks share systems. | Parallel execution | Pt. IV, Art. 17 | Parallel Execution, Concurrency Exception |
| Concurrency Exception | Exception category: parallel Tasks conflict or produce inconsistent results. | Exception management | Pt. X, Art. 6 | Concurrency Controls |
| Conditional Dependency | Dependency active only if a specified condition occurs. | Dependency architecture | Pt. IV, Art. 12 | Hard Dependency, Soft Dependency |
| Confidence Failure | Task failure state: uncertainty exceeds the permitted threshold. | Task failure states | Pt. I, Art. 7 | Confidence Threshold |
| Confidence Policy | Task Contract structure defining execution, review, and escalation confidence thresholds and the assessment method. | Task Contract anatomy | Pt. V, Art. 4 §10 | Confidence Threshold |
| Confidence Threshold | The declared uncertainty level governing whether a Task proceeds, discloses, requests review, or escalates. Confidence never replaces evidence. | Task governance | Pt. V, Art. 4 §10 | Confidence Policy, Escalation Trigger |
| Confidentiality Failure | Memory failure state: records are accessed by unauthorized actors. | Memory failure states | Pt. IX, Art. 8 | Access Control |
| Consent-Based Authority | Authority type arising from the explicit consent of the affected party. | Authority types | Pt. III, Art. 2 §3 | Authority Basis |
| Consequence Boundary | Foundational boundary: no consequence beyond authorized impact. Also the fourth Task envelope boundary. | Foundational boundaries | Pt. I, Art. 5 | Reversibility Boundary, Execution Mode |
| Consistency Failure | Guardian failure state: different standards applied to similar situations without justification. | Guardian failure states | Pt. II, Art. 4 | Guardian, Precedent |
| Constitutional Council | Higher authority to which policy uncertainty beyond Guardian jurisdiction may be routed. | Escalation routing | Pt. X, Art. 3 | Governing Body, Policy Authority |
| Constitutional Object | One of the governed units — Intent Contract, Service Execution Plan, Task Contract — that carries state, custody, and evidence. Also the four abstract objects of Pt. I, Art. 3. | Foundational model | Pt. I, Art. 3 | State Invariants, Custody |
| Constitutional Office | A role with constitutionally defined purpose, authority, prohibitions, and accountability. | Role architecture | Pt. II, Preamble | Seven Constitutional Roles |
| Constitutional Recovery | The governed restoration of the system to a constitutionally valid state after a disruption. | Recovery architecture | Pt. X, Preamble | Recovery Record, Disruption |
| Contain | Interim escalation behavior: protective action isolating affected data or systems to prevent spread. | Escalation interim behavior | Pt. III, Art. 2 §11 | Block, Containment |
| Containment | The first recovery step: stopping affected execution and protecting evidence. | Recovery process | Pt. X, Art. 7 | Contain, Constitutional Recovery |
| Context Failure | Escalation failure state: insufficient information accompanies the escalation for the authority to decide. | Escalation failure states | Pt. II, Art. 7 | Escalation Packet |
| Context Package | Task Contract section supplying governed context (prior decisions, policies, documents) with source, relevance, recency, confidence, and provenance. | Task Contract anatomy | Pt. V, Art. 4 §6 | Provenance, Required Inputs |
| Contract Failure | Task failure state: the Task Contract is incomplete, contradictory, or invalid. | Task failure states | Pt. II, Art. 3 | Validation Rules |
| Contract Gate | Gate type validating the Intent Contract and Service authority. | Guardian gates | Pt. IV, Art. 22 | Guardian Gate |
| Contract Identity | The unique identity section (ID, version, timestamps, status) required of every Intent Contract. | Intent Contract anatomy | Pt. III, Art. 2 §1 | Task Identity |
| Contractual Authority | Authority type arising from a contractual right. | Authority types | Pt. III, Art. 2 §3 | Authority Basis |
| Coordination Failure | Service failure state: Tasks complete individually but fail to produce a coherent outcome. | Service failure states | Pt. II, Art. 2 | Service, Service Success |
| Criteria Failure | Reviewer failure state: success criteria are absent, ambiguous, or unmeasurable. | Review failure states | Pt. II, Art. 5 | Success Criteria |
| Custodial Authority | Authority type arising from custody of the affected resource or data. | Authority types | Pt. III, Art. 2 §3 | Authority Basis |
| Custody | The exclusive responsibility one role holds for a constitutional object's current state at any point in its lifecycle. | State architecture | Pt. VI, Art. 5 | Custody Chain, Handoff |
| Custody Chain | The ordered sequence of custody through Principal, Service, Guardian, Task, Reviewer, and Memory across the lifecycle. | State architecture | Pt. VI, Art. 5 | Custody, Handoff Record |

## D

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Data Boundary | Task envelope boundary: the Task may access only approved data. | Authority envelope | Pt. V, Art. 8 | Data Permissions, Data Scope |
| Data Gate | Gate type validating data access, privacy, and use limitations. | Guardian gates | Pt. IV, Art. 22 | Data Permissions |
| Data Permissions | Contract section specifying approved sources, permitted fields, sensitivity, retention, and derived-data rules. | Intent Contract anatomy | Pt. III, Art. 2 §9 | Tool Permissions, Data Gate |
| Data Scope | Scope dimension defining what information may be accessed or transformed. | Scope architecture | Pt. III, Art. 6 | Data Permissions |
| Decomposition Depth | The judgment of correct Task granularity, avoiding under- and over-decomposition. | Service decomposition | Pt. IV, Art. 10 | Decomposition Tests |
| Decomposition Failure | Service failure state: Tasks are too broad, too narrow, contradictory, or incomplete. | Service failure states | Pt. II, Art. 2 | Decomposition Depth |
| Decomposition Tests | Six tests (Singularity, Authority, Verification, Failure Isolation, Handoff, Reversibility) applied before accepting a proposed Task. | Service decomposition | Pt. IV, Art. 11 | Task Decomposition |
| Delegated Authority | Authority type arising from permission delegated by another authority holder. | Authority types | Pt. III, Art. 2 §3 | Delegation, Authority Basis |
| Delegation | The transfer of authority (never accountability) from a Principal to another Principal or Service. | Authority model | Pt. I, Art. 2 §5 | Delegated Authority |
| Dependency | An explicit relationship in which a Task requires another Task's output, a decision, an approval, data, system availability, or a time event. | Dependency architecture | Pt. IV, Art. 12 | Dependency Contract, Dependency Graph |
| Dependency Contract | The structured record defining a dependency: upstream/downstream, required state and output, type, failure behavior, fallback, wait time. | Constitutional artifacts | Pt. IV, Art. 14 | Dependency, Hard Dependency |
| Dependency Exception | Exception category: a prerequisite Task fails or produces an unexpected output. | Exception management | Pt. X, Art. 6 | Dependency Failure |
| Dependency Failure | Failure state: a prerequisite is unavailable, unverified, or misordered. | Failure classification | Pt. IV, Art. 40 | Dependency, Blocked |
| Dependency Graph | The directed graph representation of Task relationships within a Service plan. | Service planning | Pt. IV, Art. 13 | Sequencing, Critical Path |
| Disruption | Any event leaving the system in a state where normal governance cannot operate (violation, authority break, state corruption, evidence loss, cascade failure, emergency action). | Constitutional recovery | Pt. X, Art. 7 | Constitutional Recovery, Recovery Record |
| Draft (Mode) | Task execution mode 3: preparing a proposed artifact for approval; does not authorize publication or transmission. | Execution modes | Pt. V, Art. 9 | Observe, Recommend, Execution Mode |
| Draft (State) | State: the object is being defined, is not executable, and authorizes no action. | Universal state model | Pt. III, Art. 3 | Clarifying, Validating |
| Dual Control | Approval pattern requiring two independent authorities for high-consequence actions. | Approval types | Pt. I, Art. 6 | Approval Gate, Segregation of Duties |
| Duplicate Prevention | Protection against duplicate external effects from retries, implemented through idempotency. | Task execution | Pt. V, Art. 11 | Idempotency, Retry Policy |

## E

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Emergency Authority | Pre-defined, narrow, expiring, recorded authority permitting minimum necessary action before normal governance can complete. | Exception architecture | Pt. X, Art. 8 | Constitutional Recovery, Retrospective Review |
| Enhanced Intent Contract | Full-rigor contract mode required for high-risk, sensitive, irreversible, rights-affecting, or autonomous multi-agent work. | Contract modes | Pt. III, Art. 14 | Minimal Intent Contract, Standard Intent Contract |
| Enhanced Task Contract | Full-rigor Task Contract with dual authorization, Guardian approval, Reviewer independence, audit logging, idempotency, and rollback. | Contract modes | Pt. V, Art. 21 | Minimal Task Contract, Standard Task Contract |
| Entry Conditions | The mandatory conditions that must all be satisfied before a role activates or a Task executes. | Role/Task lifecycle | Pt. II, Art. 1 | Exit Conditions, Ready |
| Environmental Exception | Exception category: external systems are unavailable or behave unexpectedly. | Exception management | Pt. X, Art. 6 | Tool Exception |
| Environmental Scope | Scope dimension defining which environments (sandbox, development, staging, production) are included. | Scope architecture | Pt. III, Art. 6 | Authorized Scope |
| Escalated | State: the object has generated an unresolved question routed to a higher authority. | Universal state model | Pt. IV, Art. 38 (schema); Pt. VI, Art. 1 | Escalation Packet, Interim Action |
| Escalation | Constitutional role and mechanism: the governed movement of unresolved uncertainty upward to the appropriate authority. | Seven roles | Pt. I, Art. 8 | Escalation Packet, Escalation Trigger |
| Escalation Boundary | Foundational boundary: no unresolved uncertainty in consequential work. | Foundational boundaries | Pt. I, Art. 5 | Escalation |
| Escalation Packet | The structured artifact carrying context, question, options, recommendation, urgency, interim action, routing, deadline, and fallback to the receiving authority. | Constitutional artifacts | Pt. II, Art. 7 | Escalation, Escalation Record |
| Escalation Record | The preserved record of an escalation, its routing, interim actions, response, and resolution. | Constitutional artifacts | Pt. II, Art. 6 | Escalation Packet, Memory |
| Escalation Rules | Contract section defining triggers, receiving authority, urgency, deadline, interim containment, and fallback. | Intent Contract anatomy | Pt. III, Art. 2 §11 | Escalation Trigger, Fallback Action |
| Escalation Trigger | A condition (missing authority, conflict, low confidence, excess risk, sensitive data, violation, etc.) that commands escalation. | Escalation architecture | Pt. I, Art. 8 | Stop Condition, Suppression Failure |
| Evidence | The captured proof of what occurred during execution, enabling independent verification. | Execution lifecycle | Pt. I, Art. 4 §7 | Evidence Package, Evidence Plan |
| Evidence Dependency | Dependency type: the Task may execute, but completion cannot be verified until evidence is received. | Dependency architecture | Pt. IV, Art. 12 | Dependency |
| Evidence Failure | Failure state: the actor cannot prove what occurred, or evidence is insufficient for review. | Failure classification | Pt. I, Art. 7 | Evidence Package |
| Evidence Package | The complete set of outputs, tool call records, timestamps, confidence values, and disclosures submitted for review. | Review architecture | Pt. VI, Art. 4 | Awaiting Review, Review Record |
| Evidence Plan | Service plan section identifying required Task, Service, and Outcome evidence and retention. | Service planning | Pt. IV, Art. 35 | Evidence, Review Plan |
| Exception | A condition the normal execution path cannot handle but that does not necessarily require escalation to a higher authority. | Exception management | Pt. X, Art. 6 | Exception Record, Escalation |
| Exception Record | The structured record classifying an exception, its severity, handling action, result, and impact. | Constitutional artifacts | Pt. X, Art. 6 | Exception |
| Excluded Scope | The constitutionally protected negative scope a mission must not touch. | Scope architecture | Pt. III, Art. 7 | Negative Scope, Authorized Scope |
| Execution Failure | Task failure state: the Task cannot perform the assigned action. | Task failure states | Pt. I, Art. 7 | Tool Failure |
| Execution Gate | Gate type approving external state change. | Guardian gates | Pt. IV, Art. 22 | Execution Mode |
| Execution Lifecycle | The eleven-stage constitutional lifecycle from intent expression to return to the Principal. | Foundational model | Pt. I, Art. 4 | Governance Loop |
| Execution Mode | The declared authority class of a Task: observe, recommend, draft, reversible execute, or high-impact execute. | Task governance | Pt. V, Art. 9 | Consequence Boundary |
| Executive Authority | Authority type arising from organizational executive position. | Authority types | Pt. III, Art. 2 §3 | Authority Basis |
| Executor | The human, agent, service, workflow, team, or hybrid unit assigned to perform a Task. | Service planning | Pt. IV, Art. 28 | Executor Assignment |
| Executor Assignment | The Service decision assigning each Task to an executor based on capability, authorization, reliability, cost, and conflict of interest. | Service planning | Pt. IV, Art. 28 | Segregation of Duties |
| Exit Conditions | The defined conditions through which a role or Task leaves its lifecycle, successfully or unsuccessfully. | Role/Task lifecycle | Pt. II, Art. 1 | Entry Conditions, Terminal State |
| Expiration | The condition (time-, event-, outcome-, or authority-based) ending a contract's validity. | Contract lifecycle | Pt. III, Art. 11 | Expired, Standing Mandate |
| Expired | Terminal state: the object exceeded its valid operating window. | Universal state model | Pt. III, Art. 3 | Expiration |
| External Review | Highest independence tier: review by an authority outside the immediate organizational unit. | Reviewer independence | Pt. VIII, Art. 7 | Independent Review |

## F

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Failed | Terminal state: work could not be completed due to an unrecoverable error. | Universal state model | Pt. V, Art. 5 | Failure Classification |
| Failure Classification | The mandatory typing of failures (contract, input, permission, dependency, tool, execution, validation, confidence, boundary, evidence, timeout, governance). | Failure architecture | Pt. I, Art. 7 | Failed, Exception |
| Failure Isolation Test | Decomposition test: can the Task fail without corrupting the entire mission? | Decomposition tests | Pt. IV, Art. 11 | Decomposition Tests |
| Faithful Interpretation, Principle of | The Service's interpretation must preserve objective, boundary, constraint, and success fidelity. | Service decomposition | Pt. IV, Art. 3 | Interpretation Record |
| Fallback Action | The pre-authorized action executed when an escalation deadline expires without a response. | Escalation architecture | Pt. III, Art. 2 §11 | Escalation Rules, Response Deadline |
| Final Review | Review conducted on the complete Service output and evidence package before return to the Principal; mandatory for consequential missions. | Review timing | Pt. VIII, Art. 8 | Continuous Review, Milestone Review |

## G

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Gate Failure | Service failure state: a required Guardian gate is omitted or bypassed. | Service failure states | Pt. IV, Art. 40 | Guardian Gate |
| Gate Placement Principles | Rules requiring gates before consequences, proportional to risk, defined during planning. | Guardian architecture | Pt. VII, Art. 4 | Guardian Gate Placement |
| Gate Record | The structured record of a Guardian gate: type, trigger, required state, guardian, decision, conditions, expiry. | Constitutional artifacts | Pt. IV, Art. 23 | Guardian Gate, Guardian Decision Record |
| Gate Types | The seven gate categories: Contract, Data, Tool, Risk, Communication, Execution, Release. | Guardian architecture | Pt. IV, Art. 22 | Guardian Gate |
| Geographic / Jurisdictional Scope | Scope dimension defining where authority applies (law, privacy, regulation, territory). | Scope architecture | Pt. III, Art. 6 | Authorized Scope |
| Governance Failure | Failure state: a Task violates the Codex, policy, or a required control. | Failure classification | Pt. I, Art. 7 | Architect's Codex |
| Governance Loop | The complete closed cycle from human intent through contracts, planning, execution, review, memory, and escalation, returning to the Principal. | Constitutional architecture | Pt. X, Art. 10 | Execution Lifecycle |
| Governed Intelligence | Intelligence whose every consequential action is authorized, bounded, reviewed, verified, and recorded under constitutional governance. | Foundational concept | Pt. I, Preamble | The Matrix |
| Governing Body | A higher institutional authority to which questions exceeding the Principal's authority are routed. | Escalation routing | Pt. X, Art. 3 | Constitutional Council |
| Guardian | Constitutional role evaluating whether proposed actions are constitutionally permitted before consequences occur. | Seven roles | Pt. I, Art. 4 §5 | Guardian Gate, Guardian Decision Record |
| Guardian Decision Record | The mandatory record of every Guardian decision: gate, decision, conditions, rationale, risk assessment, policy and Codex references, expiry. | Constitutional artifacts | Pt. II, Art. 4 | Guardian, Gate Record |
| Guardian Gate | A defined governance checkpoint at which the Guardian evaluates permission before work proceeds. | Guardian architecture | Pt. I, Art. 4 §3 | Gate Types, Gate Record |
| Guardian Gate Placement | The Service duty to place gates at governance-significant points, never all at the end. | Service planning | Pt. IV, Art. 21 | Gate Placement Principles |
| Guardian Independence | The requirement that the Guardian be constitutionally independent of the roles it evaluates. | Guardian architecture | Pt. VII, Art. 5 | Independence Failure |
| Guardian Review (State) | Intent Contract state requiring policy, risk, ethical, or safety assessment. | Contract lifecycle | Pt. III, Art. 3 | Awaiting Guardian |

## H

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Handoff | The explicit, acknowledged, recorded transfer of a constitutional object and its evidence between roles. | State architecture | Pt. II, Art. 8 | Custody, Acknowledgment |
| Handoff Record | The structured record of a handoff: object, roles, actors, state, evidence, timestamps, acknowledgment, timeout behavior. | Constitutional artifacts | Pt. VI, Art. 15 | Handoff, Acknowledgment Record |
| Handoff Requirements | Task Contract section defining recipient, required evidence, required disclosures, format, and acknowledgment. | Task Contract anatomy | Pt. V, Art. 4 §14 | Evidence Package |
| Handoff Test | Decomposition test: can the output be transferred clearly to another role or Task? | Decomposition tests | Pt. IV, Art. 11 | Handoff |
| Hard Dependency | Dependency type: execution cannot begin until the dependency is satisfied. | Dependency architecture | Pt. IV, Art. 12 | Soft Dependency, Conditional Dependency |
| High-Impact Execute | Task execution mode 5: action with meaningful or irreversible consequences, requiring explicit authority, elevated Guardian review, independent approval, strong evidence, and post-action verification. | Execution modes | Pt. V, Art. 9 | Execution Mode, Tier 4 |

## I

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Idempotency | Protection ensuring a retried Task cannot create duplicate external effects (key, duplicate check, safe retry behavior). | Task execution | Pt. V, Art. 11 | Retry Policy, Duplicate Prevention |
| Idempotency Key | The unique key used to detect and prevent duplicate execution of an external effect. | Task execution | Pt. V, Art. 11 | Idempotency |
| Immutability | Memory integrity requirement: committed records must not be altered; corrections are appended as superseding records. | Memory integrity | Pt. IX, Art. 3 | Memory Integrity |
| Independence Failure | Failure state in which a Guardian's or Reviewer's judgment lacks required independence. | Failure states | Pt. II, Art. 4 | Guardian Independence, Reviewer Independence |
| Independence Tiers | The graded review independence levels: Self-Review, Peer Review, Independent Review, External Review. | Reviewer independence | Pt. VIII, Art. 7 | Reviewer Independence |
| Independent Review | Review by a constitutionally separate Reviewer with no relationship to the executor; required for Tier 3–4 work. | Reviewer independence | Pt. I, Art. 4 §8 | Independence Tiers |
| Input Exception | Exception category: required data is missing, malformed, stale, or inconsistent. | Exception management | Pt. X, Art. 6 | Input Failure |
| Input Failure | Failure state: required inputs are missing, malformed, stale, or unauthorized. | Failure classification | Pt. I, Art. 7 | Required Inputs |
| Institutional Learning | The governed improvement of governance, planning, execution, and risk management from the accumulated record, without compromising constitutional controls. | Memory architecture | Pt. I, Art. 9 | Learning Constraints, Learning Domains |
| Integrity Failure | Failure state: records are altered, corrupted, or inconsistent, or an outcome is certified without verification. | Memory/Review failure states | Pt. II, Art. 5 | Memory Integrity |
| Intent | Constitutional object: the expressed desire of the Principal; the raw material from which authorized work is created. | Four constitutional objects | Pt. I, Art. 3 | Intent Contract, Valid Intent |
| Intent Contract | The constitutional instrument converting expressed intent into authorized work; the gateway of the Matrix. | Constitutional artifacts | Pt. I, Art. 4 §2 | Intent Statement, Contract Identity |
| Intent Statement | Contract section defining objective, purpose, beneficiaries, problem, and preservation requirements. | Intent Contract anatomy | Pt. III, Art. 2 §4 | Objective, Preservation Requirements |
| Interim Action / Interim Behavior | The defined behavior (continue with limitations, pause, contain, block) while an escalation is unresolved. | Escalation architecture | Pt. I, Art. 8 | Escalation Packet |
| Interpretation Failure | Service failure state: the Service misunderstands the Principal's objective. | Service failure states | Pt. II, Art. 2 | Faithful Interpretation |
| Interpretation Record | The Service artifact recording its formal interpretation of intent, assumptions, constraints, unresolved questions, and confidence. | Constitutional artifacts | Pt. IV, Art. 4 | Faithful Interpretation |
| Irreversibility | The property of an action whose effects cannot be restored; a constitutional governance threshold. | Risk architecture | Pt. I, Art. 2 §4 | Reversibility Boundary, Compensation Action |

## L

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Learning Constraints | The rules preventing learning from overriding governance: transparency, reversibility, human approval, no fabricated evidence. | Institutional learning | Pt. IX, Art. 5 | Institutional Learning |
| Learning Domains | The six areas of institutional learning: governance, planning, execution, risk, failure, and review. | Institutional learning | Pt. IX, Art. 5 | Institutional Learning |
| Learning Failure | Memory failure state: the institution fails to extract improvement from accumulated experience. | Memory failure states | Pt. IX, Art. 8 | Institutional Learning |
| Legal Authority | Authority type arising from legal mandate. | Authority types | Pt. III, Art. 2 §3 | Authority Basis |
| Lifecycle Controls | Contract section defining activation, expiration, amendment, suspension, revocation, completion, and archival rules. | Contract anatomy | Pt. III, Art. 2 §12 | Expiration, Amendment Authority |

## M

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Material Change | A change (data sensitivity, risk, permissions, dependencies, instructions, affected parties, cost, law) requiring a governed response. | Service monitoring | Pt. IV, Art. 32 | Change Detection |
| Matrix, The | The Principal–Service–Task Orchestration Matrix: the constitutional architecture for governed intelligence. | Foundational model | Preamble | Governed Intelligence, Architect's Codex |
| Memory | Constitutional role preserving the complete institutional record of every mission. | Seven roles | Pt. I, Art. 4 §10 | Memory Integrity, Provenance |
| Memory Access Record | The record of every access to institutional memory: requester, records, purpose, authorization, result. | Constitutional artifacts | Pt. IX, Art. 4 | Access Control |
| Memory Boundary | Foundational boundary: no unrecorded consequential action. | Foundational boundaries | Pt. I, Art. 5 | Memory |
| Memory Integrity | The requirements of immutability, completeness, consistency, availability, and access control on the institutional record. | Memory architecture | Pt. IX, Art. 3 | Integrity Failure |
| Milestone Review | Review at defined checkpoints, typically workstream boundaries or after critical Tasks. | Review timing | Pt. VIII, Art. 8 | Continuous Review, Final Review |
| Minimal Intent Contract | Reduced contract mode for low-risk, reversible informational work. | Contract modes | Pt. III, Art. 14 | Standard Intent Contract, Enhanced Intent Contract |
| Minimal Task Contract | Reduced Task Contract for low-risk, reversible work (summarization, classification, drafting, analysis). | Contract modes | Pt. V, Art. 19 | Standard Task Contract, Enhanced Task Contract |
| Minimum Sufficient Capability, Principle of | Use no more intelligence, authority, data, or operational power than the mission requires. | Service decomposition | Pt. IV, Art. 6 | Capability Selection Rules |
| Mission | A governed unit of work initiated by a Principal's intent and concluded by acceptance, revocation, expiration, or failure. | Foundational model | Pt. I, Art. 4 | Execution Lifecycle |
| Model Uncertainty | Risk dimension: the system's confidence in the correctness of its own action. | Risk framework | Pt. III, Art. 2 §8 | Confidence Threshold |
| Monitoring Plan | Service plan section defining metrics and thresholds for warning, pause, containment, escalation, and termination. | Service planning | Pt. IV, Art. 34 | Service-Level Stop Conditions |

## N

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Negative Scope | The explicit definition of what a mission excludes; constitutionally protected territory. | Scope architecture | Pt. I, Art. 6 | Excluded Scope, Authorized Scope |

## O

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Objective | The single outcome a contract or Task must produce; specific, outcome-oriented, bounded, testable. | Contract anatomy | Pt. III, Art. 1 | Intent Statement, Objective Boundary |
| Objective Boundary | Task envelope boundary: the Task may pursue only its assigned objective. | Authority envelope | Pt. V, Art. 8 | Authority Envelope |
| Objective Fidelity | Interpretation requirement: the plan must pursue the Principal's actual desired outcome. | Faithful interpretation | Pt. IV, Art. 3 | Faithful Interpretation |
| Observe | Task execution mode 1: retrieve or inspect information without changing external state. | Execution modes | Pt. V, Art. 9 | Execution Mode, Tier 0 |
| Operational Authority | Authority type arising from assigned operational responsibility. | Authority types | Pt. III, Art. 2 §3 | Authority Basis |
| Operational Limits | Task Contract section bounding time, cost, tool calls, retries, records affected, and data volume. | Task Contract anatomy | Pt. V, Art. 4 §11 | Capacity Exception, Stop Condition |
| Orphaned Work | A constitutional object with no acknowledged custodian, an unavailable custodian, or a stalled non-terminal state; must trigger escalation. | State architecture | Pt. VI, Art. 5 | Custody, Timeout Behavior |
| Outcome | Constitutional object: the result of completed action measured against the Principal's original intent, at Task, Service, and Principal levels. | Four constitutional objects | Pt. I, Art. 3 | Task Outcome, Principal Outcome |
| Outcome Evidence | Evidence proving the Principal's intended result occurred. | Evidence planning | Pt. IV, Art. 35 | Evidence Plan |
| Over-Decomposition | Splitting trivial steps into separate Tasks without governance benefit. | Decomposition depth | Pt. IV, Art. 10 | Under-Decomposition |
| Override Failure | Guardian failure state: a Guardian decision is overridden without proper escalation. | Guardian failure states | Pt. VII, Art. 10 | Guardian Independence |
| Owner Authority | Authority type arising from ownership of the affected resource or system. | Authority types | Pt. III, Art. 2 §3 | Authority Basis |

## P

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Parallel Execution | Concurrent Task execution, permitted only when governance is not compromised. | Service execution | Pt. IV, Art. 16 | Concurrency Controls |
| Pause / Paused | Temporary halt preserving authority and the possibility of resumption; a non-terminal exception state. | State architecture | Pt. III, Art. 2 §11 | Resume, Suspended |
| Peer Review | Independence tier: review by a non-executing agent or actor coordinated by the Service; acceptable for Tier 1–2 work. | Reviewer independence | Pt. VIII, Art. 7 | Independence Tiers |
| Permission Failure | Failure state: the actor lacks necessary authority or tool access. | Failure classification | Pt. I, Art. 7 | Tool Permissions |
| Permitted Action | Task Contract section stating the exact verb, target, method, and environment of the allowed action. | Task Contract anatomy | Pt. V, Art. 4 §4 | Execution Mode, Prohibited Actions |
| PMO | Program/portfolio management office referenced as an authority for archival transitions. | Governance bodies | Pt. VI, Art. 3 | Memory, Archived |
| Policy Authority | Higher authority for policy questions beyond Guardian jurisdiction. | Escalation routing | Pt. X, Art. 3 | Constitutional Council |
| Policy Engine | The Guardian mechanism evaluating requests against constitutional, organizational, domain, and operational policies. | Guardian architecture | Pt. VII, Art. 7 | Policy Types |
| Policy Types | The four policy classes: constitutional (inviolable), organizational, domain, operational. | Guardian architecture | Pt. VII, Art. 7 | Policy Engine |
| Post-Incident Analysis | The mandatory analysis after significant disruption covering timeline, root cause, response, impact, governance evaluation, and improvements. | Recovery architecture | Pt. X, Art. 9 | Recovery Record |
| Preservation Requirements | Intent Statement element declaring what must remain unchanged. | Intent Contract anatomy | Pt. III, Art. 2 §4 | Intent Statement |
| Principal | Constitutional role: the source of intent and the ultimate authority within the Matrix. | Seven roles | Pt. I, Art. 2 §1 | Principal Identity, Principal Outcome |
| Principal Identity | Contract section identifying the Principal: ID, name, actor type, role, verification, delegation status. | Intent Contract anatomy | Pt. III, Art. 2 §2 | Principal, Verification Method |
| Principal Outcome / Principal Success | Outcome level: whether the intended human or institutional value occurred; always the final standard. | Outcome architecture | Pt. I, Art. 3 | Task Outcome, Service Outcome |
| Progressive Commitment, Principle of | Commit resources and authority gradually as confidence, evidence, and approval increase. | Sequencing | Pt. IV, Art. 15 | Sequencing |
| Prohibited Actions | Contract section stating what the system must not do; capability never overrides a prohibition. | Contract anatomy | Pt. III, Art. 2 §6 | Negative Scope |
| Prohibited Transitions | The constitutionally forbidden state transitions (e.g., Completed → Active, Failed → Completed). | State architecture | Pt. VI, Art. 2 | State Invariants |
| Proportional Governance, Principle of | The rigor of governance must rise with the consequence of error, across authority, scope, approval, evidence, and reversibility. | Foundational model | Pt. I, Art. 6 | Risk Tier |
| Provenance | The ability to trace any fact, source, or inference back to its origin and derivation chain. | Memory architecture | Pt. I, Art. 9 | Provenance Chain, Provenance Record |
| Provenance Chain | The linked trace from output back through execution, data sources, tool calls, and contracts to the Principal. | Memory architecture | Pt. IX, Art. 2 | Provenance |
| Provenance Failure | Failure state: the origin of a recorded fact cannot be traced. | Memory failure states | Pt. II, Art. 6 | Provenance |
| Provenance Record | The structured record of a claim's sources, derivation method, confidence, assumptions, and limitations. | Constitutional artifacts | Pt. IX, Art. 2 | Provenance Chain |

## R

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Ready | Task state: all entry conditions are satisfied and execution may begin. | Task status model | Pt. V, Art. 5 | Entry Conditions, Executing |
| Recommend | Task execution mode 2: generate analysis or suggest action without performing it. | Execution modes | Pt. V, Art. 9 | Execution Mode, Draft (Mode) |
| Recording Failure | Guardian failure state: a decision is not recorded. | Guardian failure states | Pt. VII, Art. 10 | Guardian Decision Record |
| Recovery | The governed return to constitutional order after failure, preserving evidence and following authorized paths. | Failure architecture | Pt. I, Art. 7 | Constitutional Recovery |
| Recovery Record | The structured record of a recovery: disruption, containment, assessment, authority, plan, Guardian review, actions, verification, resumption. | Constitutional artifacts | Pt. X, Art. 7 | Constitutional Recovery |
| Rejected (Guardian) | Guardian decision: the action is not permitted; execution must not proceed. | Guardian decisions | Pt. I, Art. 4 | Approved, Escalated |
| Rejected (Review) | Review decision: the output fundamentally fails criteria or reveals an uncorrectable governance violation. | Review decisions | Pt. VIII, Art. 5 | Returned for Correction |
| Rejected (State) | Terminal state: the Guardian or Reviewer has rejected the work. | Universal state model | Pt. V, Art. 5 | Rejected (Guardian), Rejected (Review) |
| Release Gate | Gate type evaluating the final outcome before delivery to the Principal. | Guardian gates | Pt. IV, Art. 22 | Final Review |
| Required Inputs | Task Contract section identifying every input with source, type, trust level, sensitivity, and validation rule. | Task Contract anatomy | Pt. V, Art. 4 §5 | Input Failure, Trust Level |
| Resource Allocation | Service determination of what resources each Task may consume, aligned to priority and risk. | Service planning | Pt. IV, Art. 26 | Capacity Plan |
| Resource Failure | Service failure state: the plan exceeds available capacity or budget. | Service failure states | Pt. II, Art. 2 | Capacity Plan |
| Response Deadline | The time by which an escalation's receiving authority must respond before fallback executes. | Escalation architecture | Pt. X, Art. 5 | Fallback Action |
| Retention Policy | The governed rules for how long each record type is retained and how destruction is authorized. | Memory architecture | Pt. IX, Art. 6 | Archival |
| Retention Failure | Memory failure state: records destroyed before their retention period expires. | Memory failure states | Pt. IX, Art. 8 | Retention Policy |
| Retrospective Review | Mandatory post-hoc Guardian and Reviewer evaluation of all actions taken under emergency authority. | Emergency authority | Pt. X, Art. 8 | Emergency Authority |
| Retry Policy | Task Contract structure bounding retries: conditions, limits, delays, and non-retryable conditions. | Task Contract anatomy | Pt. V, Art. 10 | Idempotency |
| Returned for Correction | Review decision identifying specific deficiencies and returning work to the Service for bounded rework. | Review decisions | Pt. VIII, Art. 5 | Rework |
| Reversibility Boundary | Foundational boundary: no irreversible action without proportional authorization. | Foundational boundaries | Pt. I, Art. 5 | Irreversibility |
| Reversibility Test | Decomposition test: can external effects be prevented, contained, or reversed? | Decomposition tests | Pt. IV, Art. 11 | Rollback |
| Reversible Execute | Task execution mode 4: modify external state where the action can be restored; rollback must be available. | Execution modes | Pt. V, Art. 9 | Rollback Plan |
| Review Architecture | The constitutional system of independent outcome verification (Part VIII). | Review architecture | Pt. VIII | Reviewer, Review Record |
| Review Criteria | The explicit, measurable criteria — from the Intent Contract, Task completion tests, and Service evidence requirements — against which review is conducted. | Review architecture | Pt. VIII, Art. 3 | Success Criteria |
| Review Levels | The three review levels: Task, Service, and Principal. | Review architecture | Pt. VIII, Art. 2 | Principal Success |
| Review Plan | Service plan section defining what is reviewed, when, by whom, against what criteria, and the rework route. | Service planning | Pt. IV, Art. 36 | Review Architecture |
| Review Record | The mandatory record of every review: criteria evaluated, evidence assessment, decision, observations, corrections, rationale. | Constitutional artifacts | Pt. II, Art. 5 | Reviewer |
| Reviewer | Constitutional role independently verifying that completed work satisfies the governing contracts and the Principal's intent. | Seven roles | Pt. I, Art. 4 §8 | Review Record, Reviewer Independence |
| Reviewer Independence | The requirement that the Reviewer be separate from the executor, free of pressure and conflict of interest. | Review architecture | Pt. VIII, Art. 7 | Independence Tiers |
| Revocation | Permanent, governed withdrawal of a mandate, immediately ending authority. | Contract lifecycle | Pt. III, Art. 10 | Revoked, Suspension |
| Revocation Authority | The role(s) authorized to revoke a governing contract. | Lifecycle controls | Pt. III, Art. 2 §12 | Revocation |
| Revoked | Terminal state: the Principal or authorized Guardian has permanently withdrawn the mandate. | Universal state model | Pt. III, Art. 3 | Revocation |
| Rework | The bounded correction cycle following Returned for Correction; unlimited rework is a governance failure. | Review architecture | Pt. VIII, Art. 10 | Returned for Correction |
| Risk Assessment | The multi-dimension evaluation (operational, privacy, financial, legal, reputational, safety, security, irreversibility, uncertainty) preceding authorization. | Risk architecture | Pt. IV, Art. 20 | Risk Tier, Risk Score |
| Risk Failure | Service failure state: risk is incorrectly classified or insufficiently mitigated. | Service failure states | Pt. IV, Art. 40 | Risk Assessment |
| Risk Gate | Gate type evaluating consequence, reversibility, and mitigation before high-impact actions. | Guardian gates | Pt. IV, Art. 22 | Risk Tier |
| Risk Score | A weighted numeric aid for risk classification that must not replace qualitative judgment. | Risk architecture | Pt. IV, Art. 20 | Risk Assessment |
| Risk Tier | The five-tier classification: Tier 0 Informational, Tier 1 Low-Risk Reversible, Tier 2 Moderate Operational, Tier 3 High-Impact, Tier 4 Critical or Irreversible. | Risk architecture | Pt. IV, Art. 19 | Proportional Governance |
| Risk Tolerance | The Principal's declaration of acceptable risk by category; separate from urgency. | Intent Contract anatomy | Pt. III, Art. 2 §8 | Risk Assessment |
| Rollback | The authorized, verified restoration of external state to its pre-action condition. | Failure architecture | Pt. I, Art. 7 | Rollback Plan, Rolled Back |
| Rollback Plan | Task Contract section defining trigger, prior state, action, authority, verification, and notification for restoration. | Task Contract anatomy | Pt. V, Art. 4 §13 | Rollback, Compensation Action |
| Rolled Back | Terminal state: external effects have been restored to their prior state. | Universal state model | Pt. V, Art. 5 | Rollback |
| Routing Failure | Escalation failure state: the escalation cannot identify or reach the appropriate authority. | Escalation failure states | Pt. II, Art. 7 | Routing Hierarchy |
| Routing Hierarchy | The default escalation path Task → Service → Principal → Governing Body, with Guardian for governance questions. | Escalation architecture | Pt. X, Art. 3 | Escalation Routing |

## S

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Scope Boundary | Foundational boundary: no action outside authorized scope. | Foundational boundaries | Pt. I, Art. 5 | Authorized Scope |
| Scope Drift | The gradual, unamended movement of a Service beyond the Intent Contract. | Service governance | Pt. IV, Art. 30 | Scope Traceability |
| Scope Failure | Failure state: a plan or review drifts beyond authorized scope or coverage. | Failure states | Pt. II, Art. 2 | Scope Drift |
| Scope Traceability | The requirement that every Task trace to at least one authorized objective or success criterion. | Service governance | Pt. IV, Art. 31 | Scope Drift |
| Segregation of Duties | The separation of authorize, execute, and verify functions for high-risk work. | Governance principles | Pt. I, Art. 5 | Separation Boundary |
| Self-Review | Independence tier acceptable only for Tier 0 informational work with no external effects. | Reviewer independence | Pt. VIII, Art. 7 | Independence Tiers |
| Separation Boundary | Foundational boundary: no conflation of authority, execution, and verification. | Foundational boundaries | Pt. I, Art. 5 | Segregation of Duties |
| Sequencing | The governed ordering of Task execution by dependency, risk, reversibility, information gain, cost, urgency, and approvals. | Service planning | Pt. IV, Art. 15 | Progressive Commitment |
| Service | Constitutional role: the interpretive and coordinating intelligence that turns authorized intent into a governed plan. | Seven roles | Pt. I, Art. 4 §3 | Service Execution Plan |
| Service Decomposition | The disciplined transformation of a constitutional mandate into a governed system of work (Part IV). | Service architecture | Pt. IV | Task Decomposition |
| Service Evidence | Evidence proving Tasks were coordinated correctly. | Evidence planning | Pt. IV, Art. 35 | Evidence Plan |
| Service Execution Plan | The authoritative bridge between the Intent Contract and Task Contracts, defining interpretation, scope, capabilities, workstreams, tasks, dependencies, sequencing, risk, gates, rollback, resources, monitoring, evidence, review, and communication. | Constitutional artifacts | Pt. I, Art. 4 §3 | Service, Task Contract |
| Service-Level Stop Conditions | The conditions under which the entire Service must pause or stop regardless of individual Task executability. | Service governance | Pt. IV, Art. 33 | Stop Condition |
| Service Outcome / Service Success | Outcome level: whether the coordinated work satisfied the execution plan. | Outcome architecture | Pt. I, Art. 3 | Principal Outcome |
| Signatures | Contract section recording each authorizing actor's decision, conditions, timestamp, and method. | Intent Contract anatomy | Pt. III, Art. 12 (schema) | Approval Gate |
| Singularity Test | Decomposition test: does the Task have one principal objective? | Decomposition tests | Pt. IV, Art. 11 | Single Bounded Purpose |
| Single Bounded Purpose, Principle of | Every Task should have one primary purpose. | Task design principles | Pt. V, Art. 3 | Atomic Governance |
| Soft Dependency | Dependency type: execution may continue with reduced quality or confidence. | Dependency architecture | Pt. IV, Art. 12 | Hard Dependency |
| Standard Intent Contract | Contract mode for recurring workflows, internal automation, coordination, data updates, and approved external communication. | Contract modes | Pt. III, Art. 14 | Minimal Intent Contract |
| Standard Task Contract | Task Contract mode for recurring automation, record updates, drafts, coordination, and transformations. | Contract modes | Pt. V, Art. 20 | Minimal Task Contract |
| Standing Mandate / Standing Contract | A deliberately long-lived contract requiring periodic review and revalidation. | Contract lifecycle | Pt. III, Art. 2 §12 | Expiration |
| State Invariants | The invariants that every object exists in exactly one state, transitions only through authorized recorded paths, and never reverses a terminal state without a new version. | State architecture | Pt. VI, Art. 1 | Universal State Model |
| Stop Condition | A contract-defined condition commanding the Task to pause, stop, contain, rollback, or escalate; a command, not a suggestion. | Task governance | Pt. I, Art. 4 §4 | Escalation Trigger |
| Subject Scope | Scope dimension defining what entities, records, systems, or people are affected. | Scope architecture | Pt. III, Art. 6 | Authorized Scope |
| Success Criteria | The observable, testable definition of success, including positive outcomes and required non-events. | Intent Contract anatomy | Pt. III, Art. 2 §7 | Review Criteria, Verifiable Outcome |
| Suppression Failure | Escalation failure state: a trigger is ignored or overridden without authorization. | Escalation failure states | Pt. II, Art. 7 | Escalation Trigger |
| Suspended | State: execution halted pending a governance decision; resumption requires explicit reauthorization. | Universal state model | Pt. III, Art. 3 | Suspension, Paused |
| Suspension | Temporary, governed pause of execution preserving the possibility of resumption. | Contract lifecycle | Pt. III, Art. 10 | Suspended, Suspension Record |
| Suspension Record | The record documenting a suspension's reason, authority, affected work, and resolution conditions. | Constitutional artifacts | Pt. VI, Art. 8 | Suspension |

## T

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Task | Constitutional role: the smallest enforceable unit of authority, performing one bounded action under a Task Contract. | Seven roles | Pt. I, Art. 4 §4 | Task Contract |
| Task Contract | The constitutional instrument authorizing one bounded action, with fourteen core sections from identity to evidence. | Constitutional artifacts | Pt. I, Art. 4 §4 | Task, Authority Envelope |
| Task Decomposition | The Service process of creating clearly bounded, independently governable Tasks. | Service decomposition | Pt. IV, Art. 9 | Decomposition Tests |
| Task Evidence | Evidence proving what an individual Task did. | Evidence planning | Pt. IV, Art. 35 | Evidence Plan |
| Task Identity | The unique identity section required of every Task Contract. | Task Contract anatomy | Pt. V, Art. 4 §1 | Contract Identity |
| Task Outcome / Task Success | Outcome level: whether the individual unit of work produced the expected output. | Outcome architecture | Pt. I, Art. 3 | Service Outcome |
| Terminal State | A permanent state (Completed, Failed, Rejected, Cancelled, Revoked, Expired, Rolled Back, Archived) from which no return to active states is permitted. | State architecture | Pt. VI, Art. 1 | Prohibited Transitions |
| Tier 0 — Informational | Risk tier: no external state change. | Risk tiers | Pt. IV, Art. 19 | Risk Tier |
| Tier 1 — Low-Risk Reversible | Risk tier: minor internal change with easy recovery. | Risk tiers | Pt. IV, Art. 19 | Risk Tier |
| Tier 2 — Moderate Operational | Risk tier: external or internal effects requiring review. | Risk tiers | Pt. IV, Art. 19 | Risk Tier |
| Tier 3 — High-Impact | Risk tier: meaningful consequences, sensitive data, or substantial risk. | Risk tiers | Pt. IV, Art. 19 | Risk Tier |
| Tier 4 — Critical or Irreversible | Risk tier: legal, financial, safety, rights-affecting, or irreversible action. | Risk tiers | Pt. IV, Art. 19 | High-Impact Execute |
| Time Boundary | Task envelope boundary: the Task may act only during the authorized execution window. | Authority envelope | Pt. V, Art. 8 | Time Scope |
| Time Scope | Scope dimension defining when authority begins and ends. | Scope architecture | Pt. III, Art. 6 | Time Boundary |
| Timed Out | Task exception state: the Task exceeded its execution window. | Task status model | Pt. V, Art. 5 | Timeout Failure |
| Timeliness Failure | Failure state: a Guardian, Reviewer, or escalation authority does not act within the governance window. | Failure states | Pt. II, Art. 4 | Timeout Behavior |
| Timeout Behavior | The rule that every non-terminal state has a maximum duration, after which alerting and then suspension or escalation occur. | State architecture | Pt. VI, Art. 12 | Timeout Policy |
| Timeout Failure | Task failure state: the Task exceeds its execution window. | Failure classification | Pt. I, Art. 7 | Timed Out |
| Timeout Policy | The configuration of maximum state durations and the timeout action. | State architecture | Pt. VI, Art. 12 | Timeout Behavior |
| Tool Boundary | Task envelope boundary: the Task may use only authorized tools and operations. | Authority envelope | Pt. V, Art. 8 | Tool Permissions |
| Tool Exception | Exception category: an authorized tool fails, times out, or errors. | Exception management | Pt. X, Art. 6 | Tool Failure |
| Tool Failure | Failure state: an approved tool fails or returns an unusable response. | Failure classification | Pt. I, Art. 7 | Tool Exception |
| Tool Gate | Gate type validating tool permissions and environment. | Guardian gates | Pt. IV, Art. 22 | Tool Permissions |
| Tool Permissions | Contract section defining each tool's access level, permitted and prohibited operations, environment, rate limits, credentials, and approval needs. | Contract anatomy | Pt. III, Art. 2 §9 | Tool Boundary |
| Transparency Boundary | Foundational boundary: no concealed action. | Foundational boundaries | Pt. I, Art. 5 | Memory Boundary |
| Trust Level | The classification of an input or source: authoritative, verified, unverified, unknown. | Provenance | Pt. V, Art. 4 §5 | Provenance Record |

## U

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Under-Decomposition | Combining materially different authorities or risk levels in one Task. | Decomposition depth | Pt. IV, Art. 10 | Over-Decomposition |
| Universal State Model | The shared state model applying to Intent Contracts, Service Execution Plans, and Task Contracts. | State architecture | Pt. VI, Art. 1 | State Invariants |
| Urgency Classification | The honest classification of an escalation as routine, priority, urgent, or critical. | Escalation architecture | Pt. III, Art. 12 (schema) | Response Deadline |

## V

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Valid Intent | Intent that is sufficiently clear, legitimate, bounded, and actionable, containing a recognized Principal, legitimate objective, lawful authority basis, bounded scope, and verifiable outcome. | Intent governance | Pt. III, Art. 1 | Intent, Intent Contract |
| Validating | State: the object is being checked for completeness, consistency, and constitutional compliance. | Universal state model | Pt. V, Art. 5 | Validation Rules |
| Validation Failure | Task failure state: the output fails the completion test. | Failure classification | Pt. I, Art. 7 | Completion Test |
| Validation Rules | The mandatory pre-activation tests for Intent Contracts (12 tests) and Task Contracts (16 tests). | Contract governance | Pt. III, Art. 13 | Invalid Contract Conditions |
| Verifiable Outcome | The valid-intent element requiring the Principal to define how completion will be recognized. | Intent governance | Pt. III, Art. 1 | Success Criteria |
| Verification Method | The declared means of confirming Principal identity and authority, proportional to consequence. | Authority verification | Pt. III, Art. 2 §2 | Authority Verification |
| Verified | State: the Reviewer has confirmed that the work satisfies the governing criteria. | Universal state model | Pt. V, Art. 5 | Review Record, Completed |

## W

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Workstream | A collection of related Tasks serving one intermediate objective, preserving conceptual order while Tasks remain atomic. | Service decomposition | Pt. IV, Art. 8 | Task Decomposition, Atomic Work Unit |

## Named Doctrines (Cross-Listed)

| Term | Definition | Context | First Appearance | Related Terms |
|---|---|---|---|---|
| Architect's Codex | The supreme constitutional authority: ten inviolable principles that no contract, plan, task, or system may override. | Supreme law | Pt. I, Art. 10 | Codex Alignment, Governance Failure |
| Foundational Premise | Human intent is the sole legitimate source of authority for consequential machine action. | Foundational model | Pt. I, Art. 2 | Principal, Authority |
| Seven Constitutional Roles | Principal, Service, Task, Guardian, Reviewer, Memory, Escalation. | Role architecture | Pt. I, Art. 11 | Constitutional Office |

---

**Term count:** 354 entries.

*The AI Genius Blueprint™ is the intellectual property of Keion D. Edwards, MBA — Founder and Chief Architect.*
