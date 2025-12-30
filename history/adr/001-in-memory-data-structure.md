# ADR-001: In-Memory Data Structure Choice

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-12-30
- **Feature:** In-Memory Console Todo Application
- **Context:** Need to store todo items in memory for the console application. The choice of data structure affects lookup performance, ordering, and implementation complexity.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

Use Python list of Todo objects with linear search for ID lookup.

- Storage: Python list (`list[Todo]`)
- Lookup method: Linear search by ID
- Iteration order: Natural list order (matches ID sequence)

## Consequences

### Positive

- Simple implementation reduces bug risk
- Natural iteration order matches ID order (1, 2, 3, ...)
- Minimal memory overhead
- Easy to understand for beginners
- List preserves insertion order consistently

### Negative

- O(n) lookup by ID for large todo lists
- Slightly slower for bulk operations on large datasets
- Memory grows with todos (no automatic cleanup of gaps)

## Alternatives Considered

**Alternative A: Dict[int, Todo]**
- Pros: O(1) lookup by ID
- Cons: No guaranteed iteration order (though insertion order preserved in Python 3.7+), less intuitive for beginners
- Why rejected: Order guarantee important for user experience

**Alternative B: List + Dict hybrid**
- Pros: O(1) lookup + ordered iteration
- Cons: Slightly more complex implementation, dual data structures to maintain
- Why rejected: Over-engineering for expected small dataset (<100 todos)

## References

- Feature Spec: specs/001-in-memory-todo-app/spec.md
- Implementation Plan: specs/001-in-memory-todo-app/plan.md
- Related ADRs: None
- Evaluator Evidence: plan.md ADR-001 section with pros/cons analysis
