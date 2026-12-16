# Module 02 — Class mechanics and extension points

**Status:** planned.

Use the descriptor protocol and `__set_name__` for a narrowly useful carrier
configuration field. Register carrier implementations with `__init_subclass__`, then
compare explicit registration and metaclasses.

**Working artifact:** a carrier registry that validates configuration and rejects
duplicate plugins.
**New concept:** Python's class-creation and attribute-access hooks—and when to avoid
them.

**Module gate:** descriptors work across instances and inheritance, plugin registration
failures are clear, and each extension enforces a tested invariant.
