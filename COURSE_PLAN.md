# Advanced Python OOP — Course Design and Build Plan

This plan reviews the supplied `Course aid.md` and turns it into a trackable,
scenario-based course blueprint. It is the instructor checklist for building and
validating the course; it does not claim that lessons, labs, solutions, or transcripts
already exist.

## Assessment of the supplied outline

The outline is a strong advanced applied-Python syllabus: it covers modern typing,
object-model hooks, async resource lifecycles, boundary validation, design principles,
testing, architecture, and packaging. It assumes basic OOP rather than repeating an
introductory class. It should be described as **advanced Python design and OOP in
practice**, because typing, testing, async, packaging, and architecture are important
parts of the course, not merely OOP topics.

The following refinements are required before teaching its claims as universal rules:

- Keep Python 3.12 as the minimum if the course teaches PEP 695 syntax. Test the course on
  3.12 and a current stable Python. Teach 3.14 features as a clearly marked compatibility
  extension, not as syntax required by the core project.
- A frozen dataclass prevents ordinary attribute reassignment; it does not make nested
  mutable values deeply immutable. Hashability depends on the fields and dataclass
  options. Teach it as a useful value-object choice, not a universal default.
- `TypedDict` describes a shape to static type checkers; it does not validate JSON at
  runtime. `Protocol` is primarily a static structural interface; runtime-checkable
  protocols do not perform full signature/type validation.
- Pydantic validates/coerces input into a model at construction. Do not promise that
  objects can be trusted forever after one validation: mutation, configuration,
  unchecked construction, and later external inputs still matter. `model_construct()`
  must not be used for untrusted data.
- TaskGroup is a good default for **related** tasks with a shared lifetime and
  fail/cancel behavior. `gather()` and other approaches remain appropriate when their
  different result and failure semantics are intended. Teach cancellation and
  `ExceptionGroup`, not just the happy path.
- `t`-strings are structured templates, not automatically safe escaped output. A
  processor must handle values for its output context. Treat them as an optional Python
  3.14 extension, with an explicit security example.
- Deferred annotation evaluation is the Python 3.14 default, except when
  `from __future__ import annotations` is used. Do not teach that the future import has
  simply disappeared. Annotation introspection can evaluate code; do not introspect
  untrusted annotations as if they were inert strings.
- Strict typing, linting, tests, and CI are useful gates, but no type checker proves
  runtime correctness. Choose one required type checker for the course gate; present
  Pyright or mypy as an alternative/comparison rather than requiring identical behavior
  from both.
- Do not impose a blanket 90% branch-coverage target without evidence it improves this
  course. Gate on meaningful behavior, failure modes, invariants, and a stated coverage
  report instead.
- Teach patterns as candidate solutions to observed problems. The goal is to simplify
  the scenario, not to demonstrate a checklist of every named pattern.

### Additions needed for an advanced, usable course

- Object identity versus value equality, hash contracts, mutability, aliasing, and
  lifecycle/resource ownership.
- Exception design, cancellation-safe cleanup, and observability with context.
- Explicit test seams and contracts for fakes/adapters, not only unit tests of methods.
- Packaging a real installable project and running its public entry point.
- Compatibility checks: minimum Python version, supported-version CI, and a clear policy
  for optional newest-version features.
- A single end-to-end narrative with a working artifact at every module.

## Scenario: Northstar Fulfillment

Students incrementally build a small parcel-fulfillment system. Northstar receives order
payloads, checks domain rules, selects a shipping policy, reserves inventory, creates
shipments, and records the result. The system starts as a typed domain library and grows
into an installable, testable application with replaceable adapters.

The scenario is deliberately deterministic and local: fake inventory, carrier, clock,
and repository adapters make tests repeatable and do not require accounts, paid APIs, or
live network services. No module asks learners to build an ORM or a production connection
pool from scratch.

**Final working product:** a command-line fulfillment application that accepts JSON,
validates it at the boundary, converts it to domain objects, applies injected policies,
coordinates related async work with bounded concurrency, records shipments through a
repository port, and reports useful structured logs. Its public API is typed, its tests
cover invariants and failures, and one documented command runs the complete quality gate.

## Module map

Times are initial planning estimates, not measured durations. Re-estimate after the
materials exist and revise after a beginner/intermediate learner walkthrough.

| Module | Scenario milestone and working artifact | New concept |
|---|---|---|
| 00 — Start here | Set up the environment, run the baseline checks, and inspect the Northstar project | Reproducible development and course workflow |
| 01 — Type-driven domain core | A typed order/pricing library with immutable value objects and tested interfaces | Types express domain contracts; value semantics versus identity |
| 02 — Class mechanics and extension points | A working carrier-plugin registry with a reusable validated attribute | Descriptor binding and class creation hooks; when metaprogramming is not worth it |
| 03 — Async fulfillment | An async dispatch coordinator using fake inventory/carrier services | Structured concurrency, bounded work, cancellation, and async resource lifecycles |
| 04 — Policies and object-oriented design | Replace a growing shipping-rule conditional with composable policies and event handling | SOLID as diagnostic tools; composition, Strategy, Adapter, and selective pattern matching |
| 05 — Safe order ingestion | Convert raw order payloads into validated boundary models and trusted internal values | Runtime validation versus static shapes; boundary-to-domain conversion |
| 06 — Make quality enforceable | Northstar passes tests, property checks, formatting/linting, type checks, and CI | Test invariants/contracts and one reproducible quality gate |
| 07 — Architecture and observability | A runnable app with domain/application/adapter boundaries and injected dependencies | Ports/adapters, composition root, replaceable repositories, contextual observability |
| 08 — Final fulfillment release | Integrated, installable Northstar CLI plus design review and compatibility notes | Integration, trade-offs, packaging, and maintaining an architecture |

Every module must end with (1) a working Northstar capability, (2) one named concept, and
(3) a validation that proves the capability. Labs should change the learner's working
artifact; avoid disconnected toy examples unless a short example is the clearest way to
explain a mechanism.

## Student-facing module path

### Module 00 — Start here

- Prerequisites: comfortable with Python functions, collections, exceptions, modules,
  basic classes/inheritance, Git, and a terminal; basic type annotations are recommended.
- Choose Python 3.12+ and document the supported versions. Install the project and run
  the baseline checks using the selected project/dependency tool.
- **Working state:** project environment works, tests collect, and the learner can run
  the provided Northstar health/preflight command.
- **New concept:** reliable projects start from a reproducible environment and a known
  green baseline.

### Module 01 — Type-driven domain core

- Model `Order`, `LineItem`, `Money`, and pricing rules with annotated, behavior-rich
  domain objects.
- Compare dataclass, `TypedDict`, `Protocol`, and ABC based on the problem; cover
  equality/hash rules, shallow immutability, mutability, and aliasing.
- Introduce PEP 695 generic classes/functions/type aliases, with a Python 3.12 minimum
  version check.
- **Working state:** callers can build valid orders and calculate deterministic prices;
  focused tests and the chosen static checker pass.
- **New concept:** types and object semantics are part of the domain design, not
  decoration.

### Module 02 — Class mechanics and metaprogramming

- Explain descriptors through attribute access and `__set_name__`; build one reusable,
  typed field/constraint descriptor for a real carrier configuration need.
- Register carrier implementations with `__init_subclass__`; compare this with a
  metaclass and ordinary explicit registration.
- Introduce `dataclass_transform` and `singledispatch(method)` as recognition/selection
  topics, not required foundations for the application.
- **Working state:** a new carrier plugin registers and its configuration errors are
  caught with useful messages.
- **New concept:** class creation and attribute lookup can be extended, but explicit
  composition is often simpler.

### Module 03 — Async fulfillment

- Give the dispatch service an async lifecycle; teach async context managers/iterators
  only where a resource or stream makes them useful.
- Run independent inventory/carrier operations in `TaskGroup`; observe failure,
  cancellation, and `ExceptionGroup` behavior.
- Bound concurrency with a semaphore and apply `asyncio.timeout`; use `asyncio.to_thread`
  for blocking I/O demonstrations.
- Test ordering and concurrency with deterministic fakes, not timing-only tests.
- **Working state:** a batch of orders completes through a bounded async coordinator;
  failure cancels related work and owned resources close.
- **New concept:** async classes must own task/resource lifetimes and respect cancellation.

### Module 04 — Policies and Pythonic design

- Start with a concrete shipping-method conditional that is becoming difficult to
  change; refactor only the demonstrated pressure point.
- Compare inheritance with composition; use a `Protocol` strategy and injected
  callables for pricing/routing variation.
- Use `match` for event/data-shape dispatch where it improves clarity; compare with
  polymorphic dispatch.
- Introduce Adapter, Decorator, and Observer only through scenario needs; explicitly
  reject unnecessary abstractions and deep hierarchies.
- **Working state:** multiple shipping policies can be added and tested without editing
  the fulfillment orchestration.
- **New concept:** design principles are tools for making change safer, not mandatory
  pattern templates.

### Module 05 — Data validation and serialization

- Treat JSON and configuration as untrusted boundary input. Demonstrate that `TypedDict`
  does not parse or validate runtime data.
- Use Pydantic v2 for constraints, field/model validation, settings, serialization, and
  a discriminated union for order variants.
- Convert validated transport models into the internal domain model; choose immutability
  intentionally and test mutation/round-trip behavior.
- **Working state:** malformed orders produce useful boundary errors; valid payloads
  become domain orders and serialize to a documented response.
- **New concept:** validate/coerce at explicit system boundaries; keep transport and
  domain representations distinct where it helps.

### Module 06 — Testing, tooling, and quality gate

- Use pytest fixtures/parametrization, test doubles, property-based tests for value
  object invariants, and async failure/cancellation tests.
- Configure Ruff for lint/format and one required strict type checker (mypy or Pyright).
  Explain their limits and compare the other checker without making outputs an
  unmaintainable dual gate.
- Use `pyproject.toml` for tool configuration and `uv` for repeatable dependency
  management/lockfiles. Add pre-commit only if it reinforces, rather than duplicates,
  the same checks.
- Add CI that runs the same documented commands as local development.
- **Working state:** one command runs the exact lint, format, type, and test checks locally
  and in CI.
- **New concept:** quality claims become repeatable evidence, not a style preference.

### Module 07 — Architecture, dependency injection, and observability

- Organize Northstar into domain, application, and adapter layers; define inward-facing
  ports with `Protocol`.
- Inject repository, carrier, clock, and logging dependencies through constructors;
  compose concrete adapters in one composition root.
- Use in-memory fakes without monkey-patching. Add contextual standard-library logging
  and a small metrics/tracing seam where useful; avoid introducing a logging framework
  as an OOP requirement.
- Package the project with a `src/` layout and a runnable entry point.
- **Working state:** the CLI can run against in-memory and alternate adapters, and logs
  explain an order's path through fulfillment.
- **New concept:** dependency direction and composition determine how replaceable and
  testable a system is.

### Module 08 — Capstone: ship Northstar

- Design review: identify domain objects, ports, adapters, trust boundaries, concurrency
  policy, cancellation behavior, and test strategy before integration.
- Integrate ingestion, policies, plugin selection, async dispatch, repository, CLI, and
  observability into one working flow.
- Run the documented quality gate and an end-to-end test from a clean environment;
  review failure modes and trade-offs against the rubric.
- Add an optional Python 3.14 compatibility note/lab: deferred annotations and
  `annotationlib`; t-strings only as structured input to an explicitly safe
  context-specific processor; free-threaded Python as an awareness topic, not a claim
  that the project is automatically thread-safe.
- **Working state:** a clean install can validate a sample order, fulfill it with the
  deterministic adapters, and report a shipment.
- **New concept:** advanced OOP is the disciplined integration of object behavior,
  boundaries, lifecycles, and tests—not the number of patterns used.

## Instructor/student separation and repository shape

Build student work and instructor references side by side, but keep answers private:

```text
README.md
pyproject.toml
uv.lock
src/northstar/
tests/
modules/
  00-start-here/
  01-typed-domain-core/
  02-class-mechanics/
  03-async-fulfillment/
  04-policies-and-design/
  05-validation-boundaries/
  06-quality-gate/
  07-architecture-and-observability/
  08-final-capstone/
instructor/solutions/       # local/private, not in student release
instructor/tools/           # safe validation tools only
transcripts/                # instructor transcripts, ignored from student releases
advanced-python-oop.json    # local course-catalog import, explicitly Git-ignored
```

Each module should include a route README, lecture notes, practice task and focused tests,
mixed exercises, and a capstone/test where appropriate. Student stubs should fail for
the intended behavior, not fail on imports or missing dependencies. Keep instructor
solutions and transcripts separate from the public student tree. The catalog JSON is
needed locally for course-platform import, but must be excluded from Git, not deleted.

## Trackable build and validation gates

### Phase A — Confirm the course contract and bootstrap

- [ ] Confirm the scenario name and final Northstar product.
- [ ] Confirm Python 3.12+ floor and supported interpreter matrix; validate all PEP 695
  examples on the minimum version.
- [ ] Select the required type checker and dependency workflow; record their tested
  versions only after setup succeeds.
- [ ] Build README, `pyproject.toml`, lockfile, starter package, tests, and one documented
  quality-gate command.
- [ ] Create the student starter and private instructor solution layout.
- [ ] Fresh environment install passes, tests collect, preflight passes, and clean clone
  reproduces setup.
- [ ] Keep `advanced-python-oop.json` valid and locally available; verify the exact
  `.gitignore` rule prevents it from entering Git.

### Phase B — Build each module incrementally

For every module 01–08:

- [ ] Implement the Northstar reference behavior before writing claims about outputs.
- [ ] Write the learner specification and smallest focused tests that enforce behavior,
  edge cases, and intended failure modes.
- [ ] Verify the untouched student starter fails for the expected assertions and the
  instructor reference passes.
- [ ] Write the lecture in the order the learner will type/run it; each lecture ends
  with exact validation, expected result, working state, one new concept, recap, and
  Try it.
- [ ] Add exercises and a working module capstone; explicitly state what is new and what
  earlier capability it builds on.
- [ ] Execute every code example and validation command; check all file paths, expected
  test counts, and type-checker output.
- [ ] Write the instructor transcript from the actual lesson flow and validation run;
  ensure it does not contradict the student note.
- [ ] Run the complete module gate and record evidence before moving the checkpoint.

### Module-specific instructor gates

- [ ] M00: fresh setup, preflight, baseline and clean-clone route.
- [ ] M01: immutability/equality/hash edge cases; Protocol/ABC behavior; generic typing
  passes on the minimum Python.
- [ ] M02: descriptor reuse/inheritance/name binding; plugin registration collisions;
  explicit metaclass trade-off; no magic behavior without a tested invariant.
- [ ] M03: related tasks complete; failure and cancellation propagate; semaphore bounds
  concurrency; resources close; blocking work does not stall the loop.
- [ ] M04: policy extension works without modifying orchestration; tests prove behavioral
  substitutability and pattern matching is used only for the chosen dispatch case.
- [ ] M05: malformed, missing, coercible, and cross-field-invalid payloads have explicit
  outcomes; raw TypedDict data is not mistaken for validated data.
- [ ] M06: formatting, lint, type check, unit/property/async tests, and CI use the same
  pinned configuration and commands.
- [ ] M07: domain imports do not depend on infrastructure; fakes replace adapters
  directly; logs carry useful order context; package entry point works after install.
- [ ] M08: one clean end-to-end route covers invalid input, successful fulfillment,
  adapter failure, cancellation/cleanup, and useful output; rubric rewards clarity and
  justified trade-offs, not pattern count.

### Phase C — Release, walkthrough, and maintain

- [ ] Validate the full route from a clean clone and fresh virtual environment.
- [ ] Run the quality gate across the supported Python versions.
- [ ] Inspect all public files for instructor answers, local secrets, generated files, and
  the ignored catalog JSON.
- [ ] Conduct an instructor walkthrough of every command, expected result, recovery step,
  and capstone.
- [ ] Conduct a learner walkthrough; revise unclear specs and provisional time estimates.
- [ ] Tag each reviewed course state only after its release gate passes; keep checkpoints
  reproducible and never rewrite a checkpoint students may already use.
- [ ] Mark the course ready only after the capstone, catalog, transcripts, and fresh-clone
  route agree.

## Module completion record

| Module | Student artifact | Reference tests | Lesson/examples | Transcript | Clean-route gate | Status |
|---|---|---|---|---|---|---|
| 00 | Environment and baseline | Pending | Pending | Pending | Pending | Planned |
| 01 | Typed order/pricing domain | Pending | Pending | Pending | Pending | Planned |
| 02 | Carrier plugin registry | Pending | Pending | Pending | Pending | Planned |
| 03 | Bounded async dispatch | Pending | Pending | Pending | Pending | Planned |
| 04 | Composable shipping policies | Pending | Pending | Pending | Pending | Planned |
| 05 | Validated order ingestion | Pending | Pending | Pending | Pending | Planned |
| 06 | Reproducible CI quality gate | Pending | Pending | Pending | Pending | Planned |
| 07 | Packaged, observable application | Pending | Pending | Pending | Pending | Planned |
| 08 | Integrated Northstar release | Pending | Pending | Pending | Pending | Planned |

## Source checks for the reviewed language claims

- Python 3.14 release notes (deferred annotations and language changes):
  https://docs.python.org/3.14/whatsnew/3.14.html
- Annotation introspection semantics and security:
  https://docs.python.org/3.14/library/annotationlib.html
- Python 3.14 template strings:
  https://docs.python.org/3.14/library/string.templatelib.html
- Dataclass behavior and generated hash rules:
  https://docs.python.org/3.14/library/dataclasses.html
- Typing Protocol specification:
  https://typing.python.org/en/latest/spec/protocol.html
- asyncio TaskGroup documentation:
  https://docs.python.org/3.14/library/asyncio-task.html#task-groups
- Pydantic model validation behavior:
  https://docs.pydantic.dev/latest/concepts/models/
