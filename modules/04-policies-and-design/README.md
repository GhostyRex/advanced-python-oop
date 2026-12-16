# Module 04 — Policies and Pythonic design

**Status:** planned.

Start with a shipping-rule conditional that is becoming difficult to change. Refactor
using composition and a `Protocol` strategy; introduce SOLID, Adapter, Decorator,
Observer, and `match` only where the scenario demonstrates a need.

**Working artifact:** shipping policies can be added without editing dispatch
orchestration.
**New concept:** design principles guide targeted change; they are not pattern
checklists.

**Module gate:** tests prove policy behavior and that adding a policy does not alter
existing orchestration contracts.
