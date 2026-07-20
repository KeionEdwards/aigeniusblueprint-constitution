# AI Genius Blueprint™ Canonical Schema Registry

| | |
|---|---|
| **Document ID** | AGB-SR-001 |
| **Version** | 1.0 |
| **Status** | Release Candidate |
| **Classification** | Normative Reference |
| **Date** | July 19, 2026 |
| **Author** | Keion D. Edwards, MBA — Founder and Chief Architect |
| **Governing Document** | Constitution V1.0 (AGB-CON-001) |

This registry catalogs every canonical JSON schema defined in Constitution V1.0. Each schema below is reproduced verbatim from AGB-CON-001 and has been machine-validated as syntactically valid JSON. All schemas are Version 1.0. Enumerated values are expressed inline using the `"a | b | c"` convention from the source material.

**Registry index:**

| # | Schema ID | Name | Source |
|---|---|---|---|
| 1 | `AGB-SCHEMA-INTENT-001` | Intent Contract Schema | Pt. III, Art. 12 |
| 2 | `AGB-SCHEMA-TASK-001` | Task Contract Schema | Pt. V, Art. 22 |
| 3 | `AGB-SCHEMA-SEP-001` | Service Execution Plan Schema | Pt. IV, Art. 38 |
| 4 | `AGB-SCHEMA-GGR-001` | Guardian Gate Record Schema | Pt. IV, Art. 23 |
| 5 | `AGB-SCHEMA-GDR-001` | Guardian Decision Record Schema | Pt. VII, Art. 3 |
| 6 | `AGB-SCHEMA-RVR-001` | Review Record Schema | Pt. VIII, Art. 6 |
| 7 | `AGB-SCHEMA-ESC-001` | Escalation Packet Schema | Pt. X, Art. 2 |
| 8 | `AGB-SCHEMA-PROV-001` | Provenance Record Schema (Memory Record) | Pt. IX, Art. 2 |
| 9 | `AGB-SCHEMA-MEMACC-001` | Memory Access Record Schema | Pt. IX, Art. 4 |
| 10 | `AGB-SCHEMA-REC-001` | Recovery Record Schema | Pt. X, Art. 7 |
| 11 | `AGB-SCHEMA-DEP-001` | Dependency Contract Schema | Pt. IV, Art. 14 |
| 12 | `AGB-SCHEMA-AMD-001` | Amendment Record Schema | Pt. III, Art. 9 |
| 13 | `AGB-SCHEMA-STATE-001` | State Machine Schema | Pt. VI, Art. 14 |
| 14 | `AGB-SCHEMA-HND-001` | Handoff Record Schema | Pt. VI, Art. 15 |
| 15 | `AGB-SCHEMA-ACK-001` | Acknowledgment Record Schema | Pt. VI, Art. 6 |
| 16 | `AGB-SCHEMA-EXC-001` | Exception Record Schema | Pt. X, Art. 6 |
| 17 | `AGB-SCHEMA-EMG-001` | Emergency Authority Schema | Pt. X, Art. 8 |
| 18 | `AGB-SCHEMA-PIA-001` | Post-Incident Analysis Schema | Pt. X, Art. 9 |
| 19 | `AGB-SCHEMA-INTREC-001` | Interpretation Record Schema | Pt. IV, Art. 4 |
| 20 | `AGB-SCHEMA-CAP-001` | Capability Map Schema | Pt. IV, Art. 7 |
| 21 | `AGB-SCHEMA-CPL-001` | Capacity Plan Schema | Pt. IV, Art. 27 |
| 22 | `AGB-SCHEMA-RISK-001` | Risk Assessment Schema | Pt. IV, Art. 20 |
| 23 | `AGB-SCHEMA-TRC-001` | Scope Traceability Schema | Pt. IV, Art. 31 |
| 24 | `AGB-SCHEMA-TMO-001` | Timeout Policy Schema | Pt. VI, Art. 12 |
| 25 | `AGB-SCHEMA-RET-001` | Retention Policy Schema | Pt. IX, Art. 6 |

> [Editorial Note: A standalone "Role Assignment Record" schema does not exist in the Volume I source material. Executor assignment is captured within the Service Execution Plan (`tasks[].assigned_executor_id`, Pt. IV, Art. 38) and the Task Contract (`task_identity.assigned_executor_id`, `assigned_executor_type`, Pt. V, Art. 22). A dedicated schema is reserved for a future version.]

---

## 1. Intent Contract Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-INTENT-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. III, Art. 12 |
| **Purpose** | Defines the complete machine-readable structure that converts expressed intent into an authorized, bounded, verifiable mandate. |
| **Required Fields** | contract_identity, principal, authority_basis, intent_statement, authorized_scope, prohibited_actions, success_criteria, risk_tolerance, lifecycle_controls |
| **Optional Fields** | data_permissions, tool_permissions, approval_gates, escalation_rules, signatures |
| **Dependencies** | AGB-SCHEMA-SEP-001 (derives from it); AGB-SCHEMA-GDR-001 (reviews it) |

```json
{
  "intent_contract": {
    "contract_identity": {
      "intent_contract_id": "",
      "version": "1.0",
      "created_at": "",
      "updated_at": "",
      "status": "draft | clarifying | authority_pending | guardian_review | authorized | active | suspended | amended | completed | revoked | expired | archived",
      "governing_domain": ""
    },
    "principal": {
      "principal_id": "",
      "name": "",
      "actor_type": "human | team | organization | governing_body | authorized_delegate",
      "role": "",
      "verification_method": "",
      "verification_status": "unverified | pending | verified",
      "contact_channel": "",
      "delegation_status": "direct | delegated",
      "delegated_by": ""
    },
    "authority_basis": {
      "type": "owner | executive | delegated | contractual | operational | legal | custodial | consent_based",
      "source": "",
      "evidence_references": [],
      "scope_verified": false,
      "limitations": [],
      "expires_at": ""
    },
    "intent_statement": {
      "objective": "",
      "purpose": "",
      "problem_statement": "",
      "beneficiaries": [],
      "affected_parties": [],
      "preservation_requirements": [],
      "out_of_scope_outcomes": []
    },
    "authorized_scope": {
      "subjects": [],
      "systems": [],
      "data_domains": [],
      "approved_actions": [],
      "environments": [],
      "locations_or_jurisdictions": [],
      "time_window": {
        "start": "",
        "end": ""
      },
      "included_scope": [],
      "excluded_scope": []
    },
    "prohibited_actions": [],
    "success_criteria": [
      {
        "criterion_id": "",
        "criterion": "",
        "measurement": "",
        "verification_method": "",
        "required_evidence": [],
        "critical": true
      }
    ],
    "risk_tolerance": {
      "overall": "very_low | low | medium | high",
      "operational": "",
      "privacy": "",
      "financial": "",
      "legal": "",
      "reputational": "",
      "safety": "",
      "model_uncertainty": "",
      "irreversible_action_policy": "",
      "maximum_acceptable_loss": ""
    },
    "data_permissions": {
      "approved_sources": [],
      "permitted_fields": [],
      "sensitivity_level": "",
      "retention_policy": "",
      "derived_data_storage": false,
      "cross_system_transfer": false,
      "access_restrictions": []
    },
    "tool_permissions": [
      {
        "tool_id": "",
        "tool_name": "",
        "access_level": "read | write | execute | administer",
        "environment": "",
        "permitted_operations": [],
        "prohibited_operations": [],
        "rate_limit": "",
        "requires_approval": false
      }
    ],
    "approval_gates": [
      {
        "gate_id": "",
        "trigger": "",
        "required_approver_role": "",
        "required_approver_id": "",
        "approval_type": "explicit | policy | dual_control | human_review",
        "conditions": [],
        "expires_after_minutes": 0
      }
    ],
    "escalation_rules": [
      {
        "rule_id": "",
        "trigger": "",
        "route_to_role": "",
        "route_to_id": "",
        "urgency": "routine | priority | urgent | critical",
        "maximum_wait_minutes": 0,
        "interim_action": "continue_limited | pause | contain | block",
        "fallback_action": ""
      }
    ],
    "lifecycle_controls": {
      "effective_at": "",
      "expires_at": "",
      "completion_condition": "",
      "amendment_authority": [],
      "revocation_authority": [],
      "suspension_authority": [],
      "auto_suspend_conditions": [],
      "archival_policy": "",
      "review_frequency": ""
    },
    "signatures": [
      {
        "role": "",
        "actor_id": "",
        "decision": "approved | approved_with_conditions | rejected",
        "conditions": [],
        "signed_at": "",
        "signature_method": ""
      }
    ]
  }
}
```

---

## 2. Task Contract Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-TASK-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. V, Art. 22 |
| **Purpose** | Authorizes one bounded action with explicit authority, permitted action, limits, stop conditions, and evidence requirements. |
| **Required Fields** | task_identity, objective, authority_source, execution_mode, permitted_action, required_inputs, expected_output, completion_test, operational_limits, stop_conditions, handoff_requirements |
| **Optional Fields** | prohibited_actions, context_package, tool_permissions, confidence_policy, dependencies, guardian_requirements, retry_policy, idempotency, rollback_plan, audit_requirements, lifecycle_controls |
| **Dependencies** | AGB-SCHEMA-INTENT-001; AGB-SCHEMA-SEP-001; AGB-SCHEMA-GGR-001 |

```json
{
  "task_contract": {
    "task_identity": {
      "task_id": "",
      "version": "1.0",
      "parent_service_id": "",
      "intent_contract_id": "",
      "created_at": "",
      "updated_at": "",
      "status": "proposed | validating | awaiting_authorization | awaiting_guardian | authorized | ready | executing | awaiting_review | verified | completed | paused | blocked | escalated | failed | timed_out | rejected | cancelled | rolled_back | expired | revoked",
      "assigned_executor_id": "",
      "assigned_executor_type": "human | agent | service | hybrid"
    },
    "objective": {
      "statement": "",
      "expected_value": "",
      "affected_subject": "",
      "out_of_scope": []
    },
    "authority_source": {
      "principal_id": "",
      "intent_contract_id": "",
      "service_id": "",
      "authorized_by": "",
      "authority_scope": [],
      "authority_expires_at": ""
    },
    "execution_mode": "observe | recommend | draft | reversible_execute | high_impact_execute",
    "permitted_action": {
      "verb": "",
      "target": "",
      "method": "",
      "environment": ""
    },
    "prohibited_actions": [],
    "required_inputs": [
      {
        "input_id": "",
        "name": "",
        "source": "",
        "type": "",
        "required": true,
        "trust_level": "",
        "sensitivity": "",
        "validation_rule": "",
        "access_permission_reference": ""
      }
    ],
    "context_package": [
      {
        "context_id": "",
        "source": "",
        "summary": "",
        "relevance": "",
        "recency": "",
        "confidence": 0,
        "provenance_reference": ""
      }
    ],
    "tool_permissions": [
      {
        "tool_id": "",
        "tool_name": "",
        "access_level": "read | write | execute | administer",
        "environment": "",
        "permitted_operations": [],
        "prohibited_operations": [],
        "credential_scope": "",
        "rate_limit": "",
        "requires_additional_approval": false
      }
    ],
    "expected_output": {
      "type": "",
      "format": "",
      "schema_reference": "",
      "required_fields": [],
      "quality_requirements": [],
      "destination": "",
      "sensitivity": ""
    },
    "completion_test": {
      "test_type": "",
      "validator": "",
      "expected_result": "",
      "required_evidence": [],
      "minimum_confidence": 0
    },
    "confidence_policy": {
      "minimum_execution_confidence": 0,
      "review_required_below": 0,
      "mandatory_escalation_below": 0,
      "confidence_method": ""
    },
    "operational_limits": {
      "timeout_seconds": 0,
      "retry_limit": 0,
      "maximum_tool_calls": 0,
      "maximum_records_affected": 0,
      "maximum_cost_usd": 0,
      "maximum_data_volume": ""
    },
    "dependencies": [
      {
        "dependency_id": "",
        "dependency_type": "task | approval | data | system | time_event",
        "required_state": "",
        "required_output": "",
        "on_failure": "block | pause | escalate | cancel"
      }
    ],
    "guardian_requirements": {
      "required": false,
      "guardian_role_id": "",
      "approval_reference": "",
      "conditions": [],
      "expires_at": ""
    },
    "stop_conditions": [
      {
        "condition_id": "",
        "condition": "",
        "response": "pause | stop | contain | rollback | escalate",
        "escalate_to": "",
        "urgency": ""
      }
    ],
    "retry_policy": {
      "enabled": false,
      "maximum_attempts": 0,
      "retry_conditions": [],
      "non_retryable_conditions": [],
      "delay_seconds": 0,
      "idempotency_required": false
    },
    "idempotency": {
      "required": false,
      "idempotency_key": "",
      "duplicate_check": "",
      "on_duplicate": "return_existing_result | block | escalate"
    },
    "rollback_plan": {
      "required": false,
      "trigger_conditions": [],
      "prior_state_reference": "",
      "rollback_action": "",
      "authorized_executor": "",
      "verification_method": "",
      "notify_roles": []
    },
    "handoff_requirements": {
      "recipient_role": "",
      "recipient_id": "",
      "required_evidence": [],
      "required_disclosures": [],
      "handoff_format": "",
      "acknowledgment_required": true
    },
    "audit_requirements": {
      "log_inputs": true,
      "log_tool_calls": true,
      "log_outputs": true,
      "log_confidence": true,
      "log_exceptions": true,
      "retention_policy": ""
    },
    "lifecycle_controls": {
      "effective_at": "",
      "expires_at": "",
      "revocation_authority": [],
      "amendment_authority": [],
      "suspension_authority": [],
      "auto_cancel_conditions": [],
      "archival_policy": ""
    }
  }
}
```

---

## 3. Service Execution Plan Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-SEP-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IV, Art. 38 |
| **Purpose** | The authoritative bridge between the Intent Contract and the Task Contracts created to fulfill it. |
| **Required Fields** | service_identity, interpretation_record, authorized_scope, tasks, dependencies, guardian_gates, evidence_plan, review_plan, service_stop_conditions, lifecycle_controls |
| **Optional Fields** | capability_map, workstreams, sequencing, risk_architecture, rollback_architecture, resource_plan, monitoring_plan, communication_plan, scope_traceability |
| **Dependencies** | AGB-SCHEMA-INTENT-001; AGB-SCHEMA-TASK-001; AGB-SCHEMA-DEP-001 |

```json
{
  "service_execution_plan": {
    "service_identity": {
      "service_id": "",
      "version": "1.0",
      "intent_contract_id": "",
      "principal_id": "",
      "created_at": "",
      "updated_at": "",
      "status": "draft | clarifying | proposed | awaiting_guardian | authorized | active | paused | escalated | awaiting_review | completed | failed | cancelled | revoked | archived",
      "service_owner_id": ""
    },
    "interpretation_record": {
      "principal_objective": "",
      "service_interpretation": "",
      "assumptions": [],
      "known_constraints": [],
      "preservation_requirements": [],
      "unresolved_questions": [],
      "interpretation_confidence": 0,
      "clarification_required": false
    },
    "authorized_scope": {
      "included": [],
      "excluded": [],
      "approved_actions": [],
      "prohibited_actions": [],
      "environments": [],
      "data_domains": [],
      "time_window": {
        "start": "",
        "end": ""
      }
    },
    "capability_map": [
      {
        "capability_id": "",
        "name": "",
        "purpose": "",
        "required": true,
        "authorized": true,
        "executor_candidates": [],
        "tool_dependencies": [],
        "risk_level": "",
        "expected_output": ""
      }
    ],
    "workstreams": [
      {
        "workstream_id": "",
        "name": "",
        "objective": "",
        "task_ids": [],
        "entry_conditions": [],
        "exit_conditions": [],
        "owner_id": ""
      }
    ],
    "tasks": [
      {
        "task_id": "",
        "objective": "",
        "execution_mode": "",
        "risk_tier": 0,
        "priority": "",
        "assigned_executor_id": "",
        "dependency_ids": [],
        "guardian_gate_ids": [],
        "review_requirement": "",
        "status": ""
      }
    ],
    "dependencies": [
      {
        "dependency_id": "",
        "upstream_id": "",
        "downstream_id": "",
        "dependency_type": "hard | soft | conditional | evidence",
        "required_state": "",
        "required_output": "",
        "on_failure": "",
        "fallback_route": ""
      }
    ],
    "sequencing": {
      "execution_order": [],
      "parallel_groups": [],
      "critical_path": [],
      "progressive_commitment_rules": []
    },
    "risk_architecture": {
      "overall_risk_tier": 0,
      "risk_dimensions": {
        "operational": 0,
        "privacy": 0,
        "financial": 0,
        "legal": 0,
        "reputational": 0,
        "safety": 0,
        "security": 0,
        "irreversibility": 0,
        "uncertainty": 0
      },
      "mitigations": [],
      "residual_risks": []
    },
    "guardian_gates": [
      {
        "gate_id": "",
        "gate_type": "",
        "trigger": "",
        "applies_to": [],
        "guardian_id": "",
        "required_decision": "",
        "conditions": [],
        "status": ""
      }
    ],
    "rollback_architecture": {
      "task_rollbacks": [],
      "workstream_rollbacks": [],
      "service_rollback": "",
      "compensation_actions": [],
      "rollback_authorities": []
    },
    "resource_plan": {
      "human_hours": 0,
      "agent_runtime_minutes": 0,
      "budget_usd": 0,
      "api_calls": 0,
      "reserved_for_review": 0,
      "reserved_for_rollback": 0,
      "reserved_for_escalation": 0
    },
    "monitoring_plan": {
      "metrics": [],
      "warning_thresholds": [],
      "pause_thresholds": [],
      "escalation_thresholds": [],
      "termination_thresholds": []
    },
    "evidence_plan": {
      "task_evidence": [],
      "service_evidence": [],
      "outcome_evidence": [],
      "retention_policy": ""
    },
    "review_plan": {
      "task_reviews": [],
      "milestone_reviews": [],
      "final_reviewer_id": "",
      "success_criteria": [],
      "rework_route": ""
    },
    "communication_plan": [
      {
        "communication_id": "",
        "type": "",
        "sender_role": "",
        "recipient": "",
        "channel": "",
        "approval_required": false,
        "delivery_evidence_required": false
      }
    ],
    "scope_traceability": [
      {
        "task_id": "",
        "intent_objective_reference": "",
        "success_criterion_reference": "",
        "authorized": true
      }
    ],
    "service_stop_conditions": [
      {
        "condition": "",
        "response": "pause | contain | rollback | escalate | terminate",
        "route_to": ""
      }
    ],
    "lifecycle_controls": {
      "effective_at": "",
      "expires_at": "",
      "amendment_authority": [],
      "suspension_authority": [],
      "revocation_authority": [],
      "completion_condition": "",
      "archival_policy": ""
    }
  }
}
```

---

## 4. Guardian Gate Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-GGR-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IV, Art. 23 |
| **Purpose** | Records a governance gate: type, trigger, required state, assigned Guardian, decision status, conditions, and expiry. |
| **Required Fields** | gate_id, service_id, gate_type, trigger, guardian_id, decision |
| **Optional Fields** | task_id, required_before_state, conditions, expires_at |
| **Dependencies** | AGB-SCHEMA-SEP-001; AGB-SCHEMA-GDR-001 |

```json
{
  "guardian_gate": {
    "gate_id": "GG-001",
    "service_id": "SERVICE-001",
    "task_id": "TASK-007",
    "gate_type": "execution",
    "trigger": "external communication",
    "required_before_state": "ready",
    "guardian_id": "GUARDIAN-01",
    "decision": "pending",
    "conditions": [],
    "expires_at": ""
  }
}
```

---

## 5. Guardian Decision Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-GDR-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. VII, Art. 3 |
| **Purpose** | Records every Guardian decision with rationale, multi-dimension risk assessment, policy and Codex references, and expiration. |
| **Required Fields** | decision_id, gate_id, object_id, object_type, guardian_id, decision, rationale, risk_assessment, decided_at |
| **Optional Fields** | gate_type, conditions, policy_references, codex_references, expires_at, review_required_before_expiry |
| **Dependencies** | AGB-SCHEMA-GGR-001; AGB-SCHEMA-RVR-001 (governance context) |

```json
{
  "guardian_decision": {
    "decision_id": "",
    "gate_id": "",
    "gate_type": "",
    "object_id": "",
    "object_type": "intent_contract | service_plan | task_contract",
    "guardian_id": "",
    "decision": "approved | approved_with_conditions | rejected | escalated",
    "conditions": [],
    "rationale": "",
    "risk_assessment": {
      "operational": "",
      "privacy": "",
      "financial": "",
      "legal": "",
      "reputational": "",
      "safety": "",
      "irreversibility": "",
      "overall": ""
    },
    "policy_references": [],
    "codex_references": [],
    "decided_at": "",
    "expires_at": "",
    "review_required_before_expiry": false
  }
}
```

---

## 6. Review Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-RVR-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. VIII, Art. 6 |
| **Purpose** | Documents every independent review: criteria evaluated, evidence assessment, decision, observations, corrections, and rationale. |
| **Required Fields** | review_id, reviewer_id, object_id, object_type, review_level, governing_contract_id, criteria_evaluated, evidence_assessment, decision, reviewed_at |
| **Optional Fields** | reviewer_type, observations, correction_requirements, rejection_rationale, escalation_required, escalation_reason, review_duration_minutes |
| **Dependencies** | AGB-SCHEMA-INTENT-001 (success criteria); AGB-SCHEMA-TASK-001 (completion tests) |

```json
{
  "review_record": {
    "review_id": "",
    "reviewer_id": "",
    "reviewer_type": "human | agent | hybrid",
    "object_id": "",
    "object_type": "task_output | service_output | mission_outcome",
    "review_level": "task | service | principal",
    "governing_contract_id": "",
    "criteria_evaluated": [
      {
        "criterion_id": "",
        "criterion": "",
        "expected": "",
        "actual": "",
        "result": "pass | fail | partial | not_evaluated",
        "evidence_reference": "",
        "notes": ""
      }
    ],
    "evidence_assessment": {
      "completeness": "complete | partial | insufficient",
      "consistency": "consistent | inconsistent",
      "provenance_verified": true,
      "deficiencies": []
    },
    "decision": "accepted | accepted_with_observations | returned | rejected",
    "observations": [],
    "correction_requirements": [],
    "rejection_rationale": "",
    "escalation_required": false,
    "escalation_reason": "",
    "reviewed_at": "",
    "review_duration_minutes": 0
  }
}
```

---

## 7. Escalation Packet Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-ESC-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. X, Art. 2 |
| **Purpose** | Carries context, question, options, recommendation, urgency, interim action, routing, deadline, and fallback to the receiving authority; doubles as the Escalation Record on resolution. |
| **Required Fields** | escalation_id, trigger, trigger_source_role, object_id, object_type, context, question, urgency, interim_action, routing, response_deadline_minutes, fallback_action, created_at |
| **Optional Fields** | trigger_source_id, options, recommendation, recommendation_rationale, interim_action_rationale, fallback_authorization, resolved_at, resolution, resolution_authority, resolution_rationale |
| **Dependencies** | AGB-SCHEMA-INTENT-001 (escalation_rules); AGB-SCHEMA-EXC-001 |

```json
{
  "escalation_packet": {
    "escalation_id": "",
    "trigger": "",
    "trigger_source_role": "",
    "trigger_source_id": "",
    "object_id": "",
    "object_type": "intent_contract | service_plan | task_contract",
    "context": {
      "current_state": "",
      "work_completed": "",
      "work_remaining": "",
      "evidence_so_far": [],
      "relevant_contracts": [],
      "relevant_policies": [],
      "affected_parties": []
    },
    "question": "",
    "options": [],
    "recommendation": "",
    "recommendation_rationale": "",
    "urgency": "routine | priority | urgent | critical",
    "interim_action": "continue_limited | pause | contain | block",
    "interim_action_rationale": "",
    "routing": {
      "route_to_role": "",
      "route_to_id": "",
      "fallback_route_to_role": "",
      "fallback_route_to_id": ""
    },
    "response_deadline_minutes": 0,
    "fallback_action": "",
    "fallback_authorization": "",
    "created_at": "",
    "resolved_at": "",
    "resolution": "",
    "resolution_authority": "",
    "resolution_rationale": ""
  }
}
```

---

## 8. Provenance Record Schema (Memory Record)

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-PROV-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IX, Art. 2 |
| **Purpose** | Traces any fact, claim, or inference to its sources, derivation method, confidence, assumptions, and limitations. |
| **Required Fields** | record_id, subject, claim, source_type, source_references, created_by, created_at |
| **Optional Fields** | derivation_method, derivation_inputs, confidence, assumptions, limitations |
| **Dependencies** | AGB-SCHEMA-MEMACC-001; AGB-SCHEMA-RET-001 |

```json
{
  "provenance_record": {
    "record_id": "",
    "subject": "",
    "claim": "",
    "source_type": "primary | derived | inferred | external | model_generated",
    "source_references": [
      {
        "source_id": "",
        "source_name": "",
        "retrieval_method": "",
        "retrieved_at": "",
        "trust_level": "authoritative | verified | unverified | unknown",
        "data_version": ""
      }
    ],
    "derivation_method": "",
    "derivation_inputs": [],
    "confidence": 0.0,
    "assumptions": [],
    "limitations": [],
    "created_by": "",
    "created_at": ""
  }
}
```

---

## 9. Memory Access Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-MEMACC-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IX, Art. 4 |
| **Purpose** | Logs every access to institutional memory with requester, purpose, authorization, and result. |
| **Required Fields** | access_id, requester_id, requester_role, records_accessed, purpose, authorization_reference, accessed_at, data_returned |
| **Optional Fields** | — |
| **Dependencies** | AGB-SCHEMA-PROV-001 |

```json
{
  "memory_access": {
    "access_id": "",
    "requester_id": "",
    "requester_role": "",
    "records_accessed": [],
    "purpose": "",
    "authorization_reference": "",
    "accessed_at": "",
    "data_returned": "full | partial | denied"
  }
}
```

---

## 10. Recovery Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-REC-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. X, Art. 7 |
| **Purpose** | Documents a constitutional recovery from disruption detection through containment, assessment, Guardian review, execution, verification, and resumption. |
| **Required Fields** | recovery_id, disruption_type, disruption_description, detected_at, affected_objects, containment_actions, assessment, recovery_authority, recovery_plan, guardian_review, recovery_actions, verification, resumption_decision |
| **Optional Fields** | detected_by, containment_timestamp, resumption_authority, recovered_at, lessons_learned, institutional_learning_record_id |
| **Dependencies** | AGB-SCHEMA-GDR-001; AGB-SCHEMA-PIA-001 |

```json
{
  "recovery_record": {
    "recovery_id": "",
    "disruption_type": "violation | authority_break | state_corruption | evidence_loss | cascade_failure | emergency_action",
    "disruption_description": "",
    "detected_at": "",
    "detected_by": "",
    "affected_objects": [],
    "containment_actions": [],
    "containment_timestamp": "",
    "assessment": {
      "scope_of_disruption": "",
      "root_cause": "",
      "affected_parties": [],
      "reversibility": ""
    },
    "recovery_authority": "",
    "recovery_plan": [],
    "guardian_review": {
      "guardian_id": "",
      "decision": "",
      "conditions": []
    },
    "recovery_actions": [],
    "verification": {
      "constitutional_governance_restored": false,
      "state_integrity_verified": false,
      "evidence_integrity_verified": false,
      "authority_chains_verified": false
    },
    "resumption_decision": "resume | amend | terminate",
    "resumption_authority": "",
    "recovered_at": "",
    "lessons_learned": [],
    "institutional_learning_record_id": ""
  }
}
```

---

## 11. Dependency Contract Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-DEP-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IV, Art. 14 |
| **Purpose** | Formalizes an inter-Task dependency: required upstream state and output, type, failure behavior, fallback route, and wait time. |
| **Required Fields** | dependency_id, upstream_task_id, downstream_task_id, required_upstream_state, required_output, dependency_type, on_failure |
| **Optional Fields** | fallback_route, maximum_wait_time |
| **Dependencies** | AGB-SCHEMA-SEP-001; AGB-SCHEMA-TASK-001 |

```json
{
  "dependency": {
    "dependency_id": "DEP-001",
    "upstream_task_id": "TASK-001",
    "downstream_task_id": "TASK-002",
    "required_upstream_state": "verified",
    "required_output": "validated backlog",
    "dependency_type": "hard",
    "on_failure": "block",
    "fallback_route": "",
    "maximum_wait_time": "PT30M"
  }
}
```

---

## 12. Amendment Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-AMD-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. III, Art. 9 |
| **Purpose** | Records a governed change to a contract: versions, changed fields, reason, authorizer, and execution-pause requirement. |
| **Required Fields** | amendment_id, from_version, to_version, changed_fields, reason, authorized_by |
| **Optional Fields** | requires_execution_pause |
| **Dependencies** | AGB-SCHEMA-INTENT-001; AGB-SCHEMA-TASK-001 |

```json
{
  "amendment": {
    "amendment_id": "AM-002",
    "from_version": "1.0",
    "to_version": "1.1",
    "changed_fields": [
      "authorized_scope.approved_actions"
    ],
    "reason": "Principal approved external notification",
    "authorized_by": "P-001",
    "requires_execution_pause": true
  }
}
```

---

## 13. State Machine Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-STATE-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. VI, Art. 14 |
| **Purpose** | The complete machine-readable definition of states, terminal states, authorized transitions, exception transitions, and prohibited transitions. |
| **Required Fields** | states, terminal_states, transitions, exception_transitions, prohibited_transitions |
| **Optional Fields** | — |
| **Dependencies** | Applies to AGB-SCHEMA-INTENT-001, AGB-SCHEMA-SEP-001, AGB-SCHEMA-TASK-001 |

```json
{
  "state_machine": {
    "states": [
      "draft",
      "clarifying",
      "validating",
      "awaiting_authorization",
      "awaiting_guardian",
      "authorized",
      "active",
      "paused",
      "suspended",
      "escalated",
      "awaiting_review",
      "verified",
      "completed",
      "failed",
      "rejected",
      "cancelled",
      "revoked",
      "expired",
      "rolled_back",
      "archived"
    ],
    "terminal_states": [
      "completed",
      "failed",
      "rejected",
      "cancelled",
      "revoked",
      "expired",
      "rolled_back",
      "archived"
    ],
    "transitions": [
      {
        "from": "draft",
        "to": "clarifying",
        "authorized_roles": ["service", "principal"],
        "evidence_required": "clarification_request"
      },
      {
        "from": "draft",
        "to": "validating",
        "authorized_roles": ["service"],
        "evidence_required": "complete_object"
      },
      {
        "from": "validating",
        "to": "awaiting_authorization",
        "authorized_roles": ["service"],
        "evidence_required": "validation_result"
      },
      {
        "from": "awaiting_authorization",
        "to": "authorized",
        "authorized_roles": ["principal", "designated_authority"],
        "evidence_required": "authorization_decision"
      },
      {
        "from": "authorized",
        "to": "awaiting_guardian",
        "authorized_roles": ["service", "guardian_trigger"],
        "evidence_required": "gate_trigger"
      },
      {
        "from": "awaiting_guardian",
        "to": "authorized",
        "authorized_roles": ["guardian"],
        "evidence_required": "guardian_decision_record"
      },
      {
        "from": "authorized",
        "to": "active",
        "authorized_roles": ["service"],
        "evidence_required": "entry_conditions_satisfied"
      },
      {
        "from": "active",
        "to": "awaiting_review",
        "authorized_roles": ["task", "service"],
        "evidence_required": "evidence_package"
      },
      {
        "from": "awaiting_review",
        "to": "verified",
        "authorized_roles": ["reviewer"],
        "evidence_required": "review_record"
      },
      {
        "from": "verified",
        "to": "completed",
        "authorized_roles": ["service", "principal"],
        "evidence_required": "acceptance_record"
      },
      {
        "from": "completed",
        "to": "archived",
        "authorized_roles": ["memory"],
        "evidence_required": "archival_record"
      }
    ],
    "exception_transitions": [
      {
        "from": ["authorized", "active", "awaiting_review"],
        "to": "paused",
        "authorized_roles": ["principal", "service", "guardian"]
      },
      {
        "from": ["authorized", "active", "awaiting_review"],
        "to": "suspended",
        "authorized_roles": ["guardian", "principal"]
      },
      {
        "from": ["authorized", "active", "awaiting_review", "paused"],
        "to": "escalated",
        "authorized_roles": ["any"]
      },
      {
        "from": ["active", "authorized", "paused", "suspended", "escalated"],
        "to": "cancelled",
        "authorized_roles": ["principal", "service"]
      },
      {
        "from": ["active", "authorized", "paused", "suspended", "escalated"],
        "to": "revoked",
        "authorized_roles": ["principal", "guardian"]
      },
      {
        "from": ["active"],
        "to": "failed",
        "authorized_roles": ["task", "service"]
      },
      {
        "from": ["active"],
        "to": "rolled_back",
        "authorized_roles": ["service", "guardian"]
      }
    ],
    "prohibited_transitions": [
      {"from": "completed", "to": "active"},
      {"from": "revoked", "to": "active"},
      {"from": "expired", "to": "active"},
      {"from": "failed", "to": "completed"},
      {"from": "archived", "to": "any_active_state"}
    ]
  }
}
```

---

## 14. Handoff Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-HND-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. VI, Art. 15 |
| **Purpose** | Records a custody transfer between roles with evidence, acknowledgment tracking, and timeout behavior. |
| **Required Fields** | handoff_id, object_id, object_type, from_role, to_role, state_at_handoff, handoff_timestamp, acknowledgment_required |
| **Optional Fields** | from_actor_id, to_actor_id, evidence_transferred, acknowledgment_received, acknowledgment_timestamp, acknowledgment_actor_id, timeout_minutes, on_timeout |
| **Dependencies** | AGB-SCHEMA-ACK-001; AGB-SCHEMA-STATE-001 |

```json
{
  "handoff_record": {
    "handoff_id": "",
    "object_id": "",
    "object_type": "",
    "from_role": "",
    "from_actor_id": "",
    "to_role": "",
    "to_actor_id": "",
    "state_at_handoff": "",
    "evidence_transferred": [],
    "handoff_timestamp": "",
    "acknowledgment_required": true,
    "acknowledgment_received": false,
    "acknowledgment_timestamp": "",
    "acknowledgment_actor_id": "",
    "timeout_minutes": 0,
    "on_timeout": "escalate | retry | cancel"
  }
}
```

---

## 15. Acknowledgment Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-ACK-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. VI, Art. 6 |
| **Purpose** | Confirms receipt of a constitutional object, its state, and its evidence by the receiving role. |
| **Required Fields** | object_id, object_type, from_role, to_role, state_at_transfer, acknowledged, acknowledged_at, acknowledged_by, evidence_received |
| **Optional Fields** | notes |
| **Dependencies** | AGB-SCHEMA-HND-001 |

```json
{
  "acknowledgment": {
    "object_id": "",
    "object_type": "intent_contract | service_plan | task_contract",
    "from_role": "",
    "to_role": "",
    "state_at_transfer": "",
    "acknowledged": true,
    "acknowledged_at": "",
    "acknowledged_by": "",
    "evidence_received": true,
    "notes": ""
  }
}
```

---

## 16. Exception Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-EXC-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. X, Art. 6 |
| **Purpose** | Classifies and documents an operational exception, its severity, handling action, result, and impact on the outcome. |
| **Required Fields** | exception_id, exception_type, object_id, description, detected_at, severity, handling_action |
| **Optional Fields** | detected_by, handling_result, escalation_required, escalation_id, impact_on_outcome, resolved_at, resolved_by |
| **Dependencies** | AGB-SCHEMA-ESC-001 |

```json
{
  "exception_record": {
    "exception_id": "",
    "exception_type": "input | tool | dependency | capacity | environmental | concurrency",
    "object_id": "",
    "description": "",
    "detected_at": "",
    "detected_by": "",
    "severity": "low | medium | high | critical",
    "handling_action": "retry | fallback | skip | pause | escalate",
    "handling_result": "",
    "escalation_required": false,
    "escalation_id": "",
    "impact_on_outcome": "",
    "resolved_at": "",
    "resolved_by": ""
  }
}
```

---

## 17. Emergency Authority Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-EMG-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. X, Art. 8 |
| **Purpose** | Pre-defines the holder, triggers, permitted and prohibited actions, duration, reporting, and mandatory retrospective review of emergency authority. |
| **Required Fields** | authority_id, holder_role, holder_id, trigger_conditions, permitted_actions, prohibited_actions, maximum_duration_minutes, retrospective_review_required |
| **Optional Fields** | reporting_requirements, defined_in_contract |
| **Dependencies** | AGB-SCHEMA-REC-001; AGB-SCHEMA-GDR-001 (retrospective review) |

```json
{
  "emergency_authority": {
    "authority_id": "",
    "holder_role": "",
    "holder_id": "",
    "trigger_conditions": [],
    "permitted_actions": [],
    "prohibited_actions": [],
    "maximum_duration_minutes": 0,
    "reporting_requirements": [],
    "retrospective_review_required": true,
    "defined_in_contract": ""
  }
}
```

---

## 18. Post-Incident Analysis Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-PIA-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. X, Art. 9 |
| **Purpose** | Structures the mandatory retrospective after significant disruption: timeline, root cause, response, impact, governance gaps, and approved changes. |
| **Required Fields** | analysis_id, incident_references, timeline, root_cause, response_evaluation, impact, governance_evaluation, completed_at |
| **Optional Fields** | contributing_factors, governance_gaps, recommendations, approved_changes, change_authority |
| **Dependencies** | AGB-SCHEMA-REC-001; AGB-SCHEMA-PROV-001 |

```json
{
  "post_incident_analysis": {
    "analysis_id": "",
    "incident_references": [],
    "timeline": [],
    "root_cause": "",
    "contributing_factors": [],
    "response_evaluation": "",
    "impact": {
      "operational": "",
      "data": "",
      "people": "",
      "financial": "",
      "reputational": ""
    },
    "governance_evaluation": "",
    "governance_gaps": [],
    "recommendations": [],
    "approved_changes": [],
    "change_authority": "",
    "completed_at": ""
  }
}
```

---

## 19. Interpretation Record Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-INTREC-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IV, Art. 4 |
| **Purpose** | Records the Service's formal interpretation of the Principal's intent, assumptions, constraints, unresolved questions, and confidence. |
| **Required Fields** | service_id, intent_contract_id, principal_objective, service_interpretation, interpretation_confidence, clarification_required |
| **Optional Fields** | assumptions, known_constraints, preservation_requirements, unresolved_questions |
| **Dependencies** | AGB-SCHEMA-INTENT-001; AGB-SCHEMA-SEP-001 (embedded) |

```json
{
  "interpretation_record": {
    "service_id": "SERVICE-001",
    "intent_contract_id": "IC-001",
    "principal_objective": "",
    "service_interpretation": "",
    "assumptions": [],
    "known_constraints": [],
    "preservation_requirements": [],
    "unresolved_questions": [],
    "interpretation_confidence": 0.0,
    "clarification_required": false
  }
}
```

---

## 20. Capability Map Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-CAP-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IV, Art. 7 |
| **Purpose** | Catalogs required capabilities with purpose, authorization, executor candidates, tool dependencies, risk level, and expected output. |
| **Required Fields** | capability_id, name, purpose, required_for_objective, authorized, output |
| **Optional Fields** | executor_candidates, tool_dependencies, risk_level |
| **Dependencies** | AGB-SCHEMA-SEP-001 (embedded) |

```json
{
  "capability_map": [
    {
      "capability_id": "CAP-01",
      "name": "Backlog Retrieval",
      "purpose": "Retrieve active engineering work items",
      "required_for_objective": true,
      "authorized": true,
      "executor_candidates": [
        "GitHub Retrieval Agent"
      ],
      "tool_dependencies": [
        "GitHub API"
      ],
      "risk_level": "low",
      "output": "validated backlog dataset"
    }
  ]
}
```

---

## 21. Capacity Plan Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-CPL-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IV, Art. 27 |
| **Purpose** | Models available capacity and mandatory reserves for review, rollback, and escalation. |
| **Required Fields** | service_id, available_capacity, reserved_capacity |
| **Optional Fields** | — |
| **Dependencies** | AGB-SCHEMA-SEP-001 (resource_plan) |

```json
{
  "capacity_plan": {
    "service_id": "SERVICE-001",
    "available_capacity": {
      "human_hours": 20,
      "agent_runtime_minutes": 300,
      "budget_usd": 50,
      "api_calls": 5000
    },
    "reserved_capacity": {
      "escalation": 10,
      "rollback": 5,
      "review": 15
    }
  }
}
```

---

## 22. Risk Assessment Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-RISK-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IV, Art. 20 |
| **Purpose** | Scores risk across nine dimensions and assigns an overall tier; the score supports but never replaces qualitative judgment. |
| **Required Fields** | operational, privacy, financial, legal, reputational, safety, irreversibility, uncertainty, overall_tier |
| **Optional Fields** | — |
| **Dependencies** | AGB-SCHEMA-SEP-001 (risk_architecture); AGB-SCHEMA-GDR-001 |

```json
{
  "risk_assessment": {
    "operational": 2,
    "privacy": 1,
    "financial": 0,
    "legal": 0,
    "reputational": 1,
    "safety": 0,
    "irreversibility": 1,
    "uncertainty": 2,
    "overall_tier": 1
  }
}
```

---

## 23. Scope Traceability Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-TRC-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IV, Art. 31 |
| **Purpose** | Maps each Task to an authorized objective or success criterion; a Task without a valid reference must be removed, clarified, or amended. |
| **Required Fields** | task_id, intent_objective_reference, success_criterion_reference, authorized |
| **Optional Fields** | service_plan_reference |
| **Dependencies** | AGB-SCHEMA-INTENT-001; AGB-SCHEMA-SEP-001 |

```json
{
  "scope_traceability": {
    "task_id": "TASK-010",
    "intent_objective_reference": "OBJ-01",
    "success_criterion_reference": "SC-02",
    "service_plan_reference": "SP-WS-03",
    "authorized": true
  }
}
```

---

## 24. Timeout Policy Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-TMO-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. VI, Art. 12 |
| **Purpose** | Configures maximum durations for non-terminal states and the action taken on timeout. |
| **Required Fields** | awaiting_authorization_minutes, awaiting_guardian_minutes, active_maximum_minutes, paused_maximum_minutes, escalated_maximum_minutes, awaiting_review_minutes, timeout_action |
| **Optional Fields** | — |
| **Dependencies** | AGB-SCHEMA-STATE-001 |

```json
{
  "timeout_policy": {
    "awaiting_authorization_minutes": 1440,
    "awaiting_guardian_minutes": 480,
    "active_maximum_minutes": 43200,
    "paused_maximum_minutes": 10080,
    "escalated_maximum_minutes": 1440,
    "awaiting_review_minutes": 2880,
    "timeout_action": "escalate"
  }
}
```

---

## 25. Retention Policy Schema

| | |
|---|---|
| **Schema ID** | `AGB-SCHEMA-RET-001` |
| **Version** | 1.0 |
| **Source** | AGBP Vol. I, Pt. IX, Art. 6 |
| **Purpose** | Defines the retention period, basis, and destruction authorization for each record type. |
| **Required Fields** | policy_id, record_type, retention_period_days, retention_basis, destruction_authorized_by |
| **Optional Fields** | destruction_method, exceptions |
| **Dependencies** | AGB-SCHEMA-PROV-001; Memory archival |

```json
{
  "retention_policy": {
    "policy_id": "",
    "record_type": "",
    "retention_period_days": 0,
    "retention_basis": "regulatory | organizational | contractual | operational",
    "destruction_authorized_by": "",
    "destruction_method": "",
    "exceptions": []
  }
}
```

---

*The AI Genius Blueprint™ is the intellectual property of Keion D. Edwards, MBA — Founder and Chief Architect.*
