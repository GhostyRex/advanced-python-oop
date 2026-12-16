# Module 08 — Final capstone: release Northstar

**Status:** planned.

Integrate order ingestion, domain rules, carrier selection, bounded async fulfillment,
repository adapters, logs, CLI packaging, and the project quality gate. Review the
architecture against observable behavior and explain trade-offs.

**Working artifact:** from a clean install, a sample order is validated, fulfilled with
deterministic adapters, and reported as a shipment.
**New concept:** integration proves whether contracts, boundaries, and lifecycles fit
together.

Python 3.14 annotation changes, t-strings, and free-threaded Python are optional
compatibility topics, not core requirements. A t-string processor must handle
context-specific escaping; t-strings alone do not make output safe.
