# Advanced Python OOP

An advanced, scenario-based course in Python object design. You will build **Northstar
Fulfillment**: a small application that validates orders, applies shipping policies,
coordinates inventory and carrier work, and records shipment outcomes.

The course grows one working system from a typed domain core into an installable,
observable application. Every module adds a capability and a concept; tests and a
repeatable quality gate verify the work.

## Status

The initial repository bootstrap and course structure are published. Module landing
pages describe the planned route; lecture notes, exercises, reference solutions, and
transcripts are not published yet. Do not treat planned lesson paths or timings as
finished course material.

## Prerequisites

- Python 3.12 or newer
- Comfortable use of functions, collections, exceptions, modules, and Git
- Basic classes, inheritance, and type annotations
- A terminal and internet access for the initial tool installation

## Setup

Install [uv](https://docs.astral.sh/uv/), then run from the repository root:

```text
uv sync --locked
uv run python -m northstar
uv run python scripts/check.py
```

The starter command prints that the course scaffold is ready. The quality gate runs
Ruff linting, Ruff formatting validation, strict mypy checks, and pytest. The project
supports Python 3.12+; PEP 695 examples will be checked on the minimum supported version.

## Course route

| Module | Northstar milestone | New concept |
|---|---|---|
| 00 | Set up the environment and prove the baseline | Reproducible development |
| 01 | Build the typed order and pricing core | Domain types and value semantics |
| 02 | Add a carrier plugin registry | Descriptors and class creation |
| 03 | Coordinate fulfillment asynchronously | Structured concurrency and cancellation |
| 04 | Add replaceable shipping policies | Composition and design principles |
| 05 | Ingest and validate order payloads | Runtime validation boundaries |
| 06 | Enforce the quality gate | Invariants, property tests, and CI |
| 07 | Package and observe the application | Ports, adapters, and dependency injection |
| 08 | Release Northstar end to end | Integration and justified trade-offs |

Start at [`modules/00-start-here/README.md`](modules/00-start-here/README.md), then follow
the modules in order from [`modules/README.md`](modules/README.md).

## Instructor and catalog files

The reviewed build plan is [`COURSE_PLAN.md`](COURSE_PLAN.md). Instructor solutions and
course-platform catalog imports are not part of the student checkout. The local
`advanced-python-oop.json` catalog is intentionally ignored by Git and should remain on
the course author's machine.
