# AI Genius Blueprint™ Versioning & Amendment Policy

| | |
|---|---|
| **Document ID** | AGB-VA-001 |
| **Version** | 1.0 |
| **Status** | Release Candidate |
| **Classification** | Normative (Governance) |
| **Date** | July 19, 2026 |
| **Author** | Keion D. Edwards, MBA — Founder and Chief Architect |
| **Governing Document** | Constitution V1.0 (AGB-CON-001) |

This policy governs versioning and amendment of the Constitution and its supporting program documents. It applies the Constitution's own amendment doctrine (AGBP Vol. I, Pt. III, Art. 9; Pt. V, Art. 16; Pt. VI, Art. 1–2) to the documents themselves.

---

## 1. Semantic Versioning

Documents carry a `MAJOR.MINOR[.PATCH]` version (e.g., 1.0, 1.1, 2.0, 1.0.1).

| Change class | Version bump | Examples |
|---|---|---|
| **Major** | 2.0 | Changes that alter constitutional meaning: adding/removing/redefining a role, boundary, Codex principle, state, prohibited transition, or constitutional rule; changing a MUST/MUST NOT provision; removing or renumbering existing Articles; breaking schema changes (removed/renamed fields, changed enums or semantics). |
| **Minor** | 1.1 | Backward-compatible additions: new Articles or Sections that do not alter existing provisions; new optional schema fields; new glossary, taxonomy, or index entries; new informative examples. |
| **Patch** | 1.0.1 | Non-substantive corrections: typography, formatting, citation fixes, clarified wording that does not change normative meaning. |

A single critical change elevates the entire release: any Codex-touching change is Major regardless of size. The Architect's Codex itself is timeless and principle-based (Pt. I, Art. 12); a change to the Codex is an extraordinary act requiring the Founder's explicit authorization and MUST NOT be made by ordinary amendment.

## 2. What May Never Change Silently

Consistent with Pt. IX, Art. 3 (Immutability) and Pt. I, Art. 13(e):

- (a) A released version MUST NOT be edited in place. Corrections are issued as new versions that reference and supersede the prior version.
- (b) Article and clause numbering in a released Major version MUST remain stable; new material is appended, not inserted with renumbering, within a Major line.
- (c) No amendment may waive, suspend, or contradict the Architect's Codex (Pt. I, Art. 10, § 2).

## 3. Amendment Proposal Process

Mirroring the Amendment Record doctrine (Pt. III, Art. 9):

1. **Proposal.** Any contributor MAY propose an amendment. The proposal MUST identify: affected document and provisions (full citations per AGB-CN-001), the changed text (before/after), the reason, and the proposed version class (major/minor/patch).
2. **Amendment Record.** Every accepted proposal produces an Amendment Record: amendment ID, from-version, to-version, changed fields/provisions, reason, authorizing role, effective date, and affected downstream documents (Glossary, Taxonomy, Registry, Index).
3. **Impact Review.** The editor MUST verify cross-document consistency: citations, glossary entries, taxonomy classifications, schema registry entries, and the cross-reference index MUST be updated in the same release.
4. **Schema Amendments.** Any schema change MUST be re-validated as syntactically valid JSON, and its registry entry (AGB-SR-001) MUST be updated with the new version.

## 4. Review and Approval Requirements

Applying proportional governance (Pt. I, Art. 6) and segregation of duties (Pt. IV, Art. 29):

| Change class | Required approval |
|---|---|
| Patch | Standards Editor review. |
| Minor | Standards Editor review plus independent reviewer sign-off (the proposer MUST NOT be the sole reviewer). |
| Major | Independent review plus explicit approval of the Founder and Chief Architect (Keion D. Edwards, MBA). |
| Codex change | Founder authorization only; retrospective publication of full rationale. |

No proposer may approve their own amendment for Minor or Major changes. All approvals are recorded in the Amendment Record.

## 5. Historical Preservation

- (a) Every released version MUST be preserved verbatim and remain retrievable (Pt. IX, Art. 3, 6).
- (b) Release history MUST be maintained in version control; tags mark each release (e.g., `constitution-v1.0`).
- (c) Superseded versions are marked `Superseded` but never deleted or altered.
- (d) The pre-editorial source material (AGB-CON-001-SOURCE) is preserved as the provenance record of Version 1.0.

## 6. Backward Compatibility Rules

- (a) Minor and Patch releases MUST be backward compatible: any contract, plan, task, or implementation valid under 1.x remains valid under 1.y (y > x).
- (b) Major releases MAY break compatibility but MUST include a migration note identifying every breaking change and its remediation.
- (c) Citations to a prior Major version remain valid when qualified with the version (`AGBP Vol. I (V1.0), …`) per AGB-CN-001 § 1.
- (d) Instruments executed under a prior version continue to be governed by that version until amended; new instruments SHOULD adopt the current version.

---

*The AI Genius Blueprint™ is the intellectual property of Keion D. Edwards, MBA — Founder and Chief Architect.*
