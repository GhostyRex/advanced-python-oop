# Module 01 — Type-driven domain core

**Status:** planned.

Model Northstar orders, line items, money, and pricing rules. Explore dataclass value
semantics, equality and hashing, deliberate immutability, `Protocol` versus ABC, runtime
limits of `TypedDict`, and PEP 695 generics.

**Working artifact:** a typed order and pricing library with focused behavioral tests.
**New concept:** type contracts and value semantics are part of domain design.

**Module gate:** generic examples pass on Python 3.12, invalid domain states are rejected
as specified, and the configured static type check succeeds.
