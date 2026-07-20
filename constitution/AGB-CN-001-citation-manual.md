# AI Genius Blueprint™ Citation Manual

| | |
|---|---|
| **Document ID** | AGB-CN-001 |
| **Version** | 1.0 |
| **Status** | Release Candidate |
| **Classification** | Normative Reference |
| **Date** | July 19, 2026 |
| **Author** | Keion D. Edwards, MBA — Founder and Chief Architect |
| **Governing Document** | Constitution V1.0 (AGB-CON-001) |

This manual defines the official citation standard for the AI Genius Blueprint™ Principal–Service–Task Orchestration Matrix, Volume I.

---

## 1. Full Citation Format

The canonical full-form citation is:

```
AGBP Vol. I, Pt. III, Art. 4, § 2(c)
```

Components, in order:

| Component | Form | Meaning |
|---|---|---|
| `AGBP` | Fixed abbreviation | AI Genius Blueprint™ Principal–Service–Task Orchestration Matrix |
| `Vol. I` | Roman numeral | Volume (Volume I: The Systems Architecture) |
| `Pt. III` | Roman numeral | Part (I–X) |
| `Art. 4` | Arabic numeral | Article within the Part |
| `§ 2` | Arabic numeral | Section within the Article |
| `(c)` | Lowercase letter in parentheses | Clause within the Section or Article |

Omit trailing components that do not apply. Citing an entire Article: `AGBP Vol. I, Pt. VII, Art. 5`. Citing a clause directly under an Article (no Section): `AGBP Vol. I, Pt. I, Art. 13(j)`.

First citation in any document SHOULD include the version: `AGBP Vol. I (V1.0), Pt. III, Art. 4, § 2(c)`.

## 2. Short-Form Conventions

After a full citation has appeared, later references MAY use:

- **Abbreviated:** `Pt. III, Art. 4, § 2(c)` — when the Volume is unambiguous.
- **Id. form:** `Id., § 3` — immediately repeated citation to the same Article, different Section.
- **Named element:** `the Intent Contract (Pt. III)` — when referring to a whole Part by its subject.
- **Codex principles:** `Codex Principle 7` cites the numbered principle in `AGBP Vol. I, Pt. I, Art. 10, § 1(g)`. Both forms are valid; the Codex form is preferred in prose.
- **Constitutional Rules:** the closing rule sets may be cited as `Rules of the Task Contract, cl. (d)` = `Pt. V, Art. 24(d)`.

## 3. Citing Program Documents

Program documents are cited by Document ID and, where applicable, internal locator:

| Document | ID | Example |
|---|---|---|
| Constitution | AGB-CON-001 | `AGB-CON-001, Pt. VI, Art. 14` |
| Glossary | AGB-GL-001 | `AGB-GL-001, s.v. "Authority Envelope"` |
| Taxonomy | AGB-TX-001 | `AGB-TX-001, cat. 3 (Constitutional States)` |
| Schema Registry | AGB-SR-001 | `AGB-SR-001, AGB-SCHEMA-TASK-001` |
| Citation Manual | AGB-CN-001 | `AGB-CN-001, § 4` |
| Cross-Reference Index | AGB-CR-001 | `AGB-CR-001, "Guardian"` |
| Versioning & Amendment Policy | AGB-VA-001 | `AGB-VA-001, § 3` |
| Release Notes | AGB-RN-001 | `AGB-RN-001` |

- **Schemas** are cited by Schema ID, optionally with a JSON path: `AGB-SCHEMA-INTENT-001, $.intent_contract.risk_tolerance`.
- **Glossary terms** are cited with *sub verbo* (`s.v.`) followed by the quoted term.
- **Taxonomy entries** are cited by category number and element name.

## 4. Examples

**In prose:**

> A Task must not enlarge its own authority (AGBP Vol. I, Pt. V, Art. 24(d)), and any tool permission must be no broader than the Task's objective (Pt. V, Art. 4, § 7).

**In a footnote:**

> ¹ AGBP Vol. I (V1.0), Pt. VII, Art. 5, § 1(a) (Guardian independence); see also Codex Principle 6.

**In a technical document or code comment:**

```text
# Enforces AGBP Vol. I, Pt. VI, Art. 2, § 3(d): Failed → Completed is a
# prohibited transition. Schema: AGB-SR-001, AGB-SCHEMA-STATE-001.
```

**In a compliance matrix:**

| Control | Citation |
|---|---|
| Independent review before release | AGBP Vol. I, Pt. VIII, Art. 11(a) |
| Escalation trigger suppression prohibited | AGBP Vol. I, Pt. X, Art. 11(a) |
| Record immutability | AGBP Vol. I, Pt. IX, Art. 3, § 1(a) |

## 5. Rules

- (a) Citations MUST use the numbering of the compiled Constitution (AGB-CON-001), not the pre-editorial source material.
- (b) A citation to a normative provision MUST resolve to a provision containing normative language; explanatory prose SHOULD be cited as "(informative)".
- (c) Version-sensitive citations MUST include the Constitution version when citing across versions.
- (d) Trademark form "AI Genius Blueprint™" MUST be used on first reference in any published document; `AGBP` thereafter.

---

*The AI Genius Blueprint™ is the intellectual property of Keion D. Edwards, MBA — Founder and Chief Architect.*
