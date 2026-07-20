# Sovereign OS v1.2

A deterministic audit framework that evaluates whether real-world actions
(**deltas**) satisfy declared intentions (**intents**). Sovereign OS is a state
machine with contamination detection, evidence validation, predicate
unification, and an Ongoing Discrepancy Rate (ODR) breach detector.

Core library is pure stdlib — zero runtime dependencies. Python 3.11+.

## Install

```bash
cd sovereign_os
pip install -e ".[dev]"   # dev extras: pytest, pytest-cov
```

## Quick start

```python
from sovereign_os import CAL_decide, Context

ctx = Context.create_default()  # ODR window 5, min hits 1, state ACTIVE

output, result = CAL_decide(
    "I: OPERATOR->SET(STATUS:CASE-200, VAL:ENUM{APPROVED})@ADMIN!2#CASEWORK",
    "D: REGISTRY: SET(STATUS:CASE-200, VAL:ENUM{APPROVED})?EVID:REF{DOC-200}",
    ctx,
)
print(output)          # Output.ACTIVE
print(result.passed)   # True
print(result.reasons)  # ['RC_COERENT_PASS']
```

### Governance layer (agentic interface)

The governance layer lets agents declare intents, lets external systems report
deltas, and enforces pause/rollback/continue decisions in real time:

```python
from sovereign_os.governance import DeltaReport, GovernanceEngine, IntentDeclaration

engine = GovernanceEngine()
engine.event_bus.subscribe("odr.breach", lambda v: print("BREACH:", v.recommendations))

intent = engine.declare_intent(
    IntentDeclaration.create("I: AGENT->SET(STATUS:TASK-001, VAL:STATE{COMPLETE})")
)
verdicts = engine.submit_delta(
    DeltaReport.create(
        "D: CI: SET(STATUS:TASK-001, VAL:STATE{COMPLETE})?EVID:REF{PR-42}",
        source_system="CI",
    )
)
print(verdicts[0].output, verdicts[0].recommendations)

# What-if analysis without touching real state:
engine.simulate(intent.intent_id, "D: SIM: SET(STATUS:TASK-001, VAL:STATE{COMPLETE})")

# Persistence:
state = engine.snapshot()
engine = GovernanceEngine.from_snapshot(state)
```

Run the fixture harness and the agent scenario:

```bash
python examples/run_harness.py
python examples/agent_scenario.py
```

Run the tests:

```bash
pytest -v --tb=short
pytest --cov=sovereign_os --cov-report=term-missing
```

## The grammar

**Intent** — what an actor wants to achieve:

```
I: ACTOR->PRED(OBJ, VAL:TYPE{VALUE})@LAYER!PRIORITY#TAGS
```

`@LAYER`, `!PRIORITY`, and `#TAGS` are optional, in any combination. `#`
delimits the tag list, so object identifiers use `-` (`CASE-123`), never `#`.

**Delta** — what actually happened, one or more events separated by `;`:

```
D: SOURCE: PRED(OBJ, VAL:TYPE{VALUE})?EVID:KIND{REF}; PRED(...)
```

Text inside `{...}` is opaque: commas, semicolons, and `?` inside braces never
split anything.

## Architecture

```
sovereign_os/
├── models.py         # Enums (Layer, State, Output), dataclasses, reason codes
├── exceptions.py     # ParseError, ValidationError
├── parser.py         # parse_intent(), parse_delta(), brace-aware helpers
├── evidence.py       # EVIDENCE_REQUIRED set, has_required_evidence()
├── predicates.py     # predicate_equivalents(), event_satisfies_intent()
├── contamination.py  # detect_contamination()
├── odr.py            # update_odr_and_check()
├── cal.py            # CAL_decide() — the decision engine (imports everything;
│                     #                nothing imports from it)
└── governance/       # Agentic layer on top of the core (core never imports it)
    ├── models.py           # IntentDeclaration, DeltaReport, Verdict, GovernanceState
    ├── errors.py           # GovernanceError, IntentNotFoundError, ContextRestoreError
    ├── event_bus.py        # EventBus — synchronous pub/sub hooks
    ├── context_manager.py  # serialize / restore / fork / diff contexts
    ├── intent_store.py     # IntentStore — registry with TTL expiry + object matching
    ├── delta_ingestion.py  # DeltaIngestion — validate + route deltas to intents
    ├── arbiter.py          # Arbiter — CAL_decide + verdicts + recommendations
    └── engine.py           # GovernanceEngine — orchestrator, snapshot/restore
```

### CAL decision precedence

`CAL_decide(intent_str, delta_str, ctx)` mutates `ctx` in place and returns
`(Output, AuditResult)`:

1. **Contamination** — commentary/narrative in the delta → `REDESIGN_REQUIRED`
   (`RC_ROLE_CONTAMINATION`). Role bleed poisons the report; no ODR slot is
   consumed.
2. **FC-1 flag** — `ctx.fc1_flag` → `PAUSED` (`RC_FC1_LAYER_COLLAPSE`).
3. **Audit** — unify the intent against the delta's events:
   - no events → `RC_NO_DELTA`
   - no satisfying event → `RC_DELTA_MISMATCH`
   - satisfying event without required evidence → `RC_UNVERIFIABLE_SUCCESS_SIGNAL`
   - satisfying event with evidence → pass, `RC_COERENT_PASS`
4. **ODR** — record the outcome in the rolling window; a full window with fewer
   than `odr_min_hits` passes → `PAUSED` (`RC_ODR_BREACH`).
5. **Rollback** — previously `PAUSED`, audit failed, and a rollback anchor
   exists → `ROLLBACK`.
6. **Recovery** — audit passed → state becomes `ACTIVE`, anchor updated.
7. **Default** — occasional failure is allowed → `ACTIVE`.

### Predicate equivalence

- `GAIN` is satisfied by `GAIN` or `SET`
- `LOSE` is satisfied by `LOSE` or `SET`
- Special case: `LOSE(CONSTRAINT:X, VAL:BOOL{TRUE})` is satisfied by
  `SET(CONSTRAINT:X, VAL:BOOL{FALSE})`

### Evidence rules

`SET, GAIN, LOSE, VERIFY, RECEIVE, PAY, SUBMIT` require evidence. `SUBMIT`
specifically requires an `EVID:REF{...}` token; the others accept any
`EVID:*` token. Predicates outside this set (e.g. `ACK`) pass regardless.

### Reason codes

`RC_COERENT_PASS` keeps its original spelling for backward compatibility with
existing logs; `RC_COHERENT_PASS` is provided as a forward-facing alias.
