# Module 03 — Async fulfillment

**Status:** planned.

Coordinate independent inventory and carrier operations with `asyncio.TaskGroup`.
Practice bounded concurrency, timeouts, cancellation, `ExceptionGroup`, and cleanup;
blocking work must not stall the event loop.

**Working artifact:** a deterministic async dispatch coordinator using fake adapters.
**New concept:** structured concurrency ties related task lifetimes to their owner.

**Module gate:** success, failure, cancellation, concurrency bounds, and resource cleanup
are tested without relying on flaky timing thresholds.
