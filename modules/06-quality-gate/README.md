# Module 06 — Testing, tooling, and quality gate

**Status:** bootstrap quality checks are available; module lessons are planned.

Extend the bootstrap gate with pytest contracts and fakes, Hypothesis invariants, Ruff,
strict mypy, `uv` lockfiles, and CI using the same commands as local development.

**Working artifact:** one command runs the complete local quality gate and the same gate
passes in CI.
**New concept:** quality claims should be repeatable evidence; no individual tool proves
runtime correctness.

**Module gate:** formatting, lint, type checks, property/behavior tests, and CI agree on
the configured project baseline.
