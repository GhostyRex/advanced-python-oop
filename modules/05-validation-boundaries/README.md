# Module 05 — Data validation and serialization

**Status:** planned.

Treat incoming JSON as untrusted. Validate it with Pydantic v2, distinguish runtime
validation from `TypedDict` annotations, convert transport models into domain values,
and define serialization behavior explicitly.

**Working artifact:** valid orders become domain objects; invalid input gets useful
boundary errors.
**New concept:** validation belongs at explicit trust boundaries, not throughout every
internal method.

**Module gate:** malformed, coercible, and cross-field-invalid payloads have documented
outcomes; unchecked construction is never used for untrusted input.
