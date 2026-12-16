# Module 07 — Architecture, dependency injection, and observability

**Status:** planned.

Separate Northstar's domain, application, and adapter layers. Define ports with
`Protocol`, inject repositories, carriers, and clocks through constructors, compose
dependencies at one entry point, and log fulfillment context.

**Working artifact:** an installable CLI runs against replaceable adapters and produces
useful order-level logs.
**New concept:** dependency direction and composition determine testability and
replaceability.

**Module gate:** domain code imports no infrastructure, adapters can be replaced with
fakes without monkey-patching, and the installed command works.
