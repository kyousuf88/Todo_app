# ADR-002: Todo ID Generation Strategy

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-12-30
- **Feature:** In-Memory Console Todo Application
- **Context:** Need stable unique identifiers for todo items. IDs must be user-friendly for beginners while maintaining uniqueness within a session.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

Sequential integer counter starting at 1, never reused.

- Start value: 1
- Increment: +1 per new todo
- Reuse: Never (IDs permanently assigned)
- Scope: Single session only (in-memory)

## Consequences

### Positive

- User-friendly: Simple mental model ("item 1", "item 2")
- Predictable: Users can anticipate next ID
- Clear error messages: "Todo 5 not found" is intuitive
- Simple implementation: Single counter variable
- Matches clarified spec requirement exactly

### Negative

- ID gaps when todos are deleted (IDs 1, 3 remain after deleting 2)
- Not suitable for distributed systems (no coordination)
- IDs reset on application restart
- Sequential nature reveals count of todos created

## Alternatives Considered

**Alternative A: UUID (Version 4)**
- Pros: Globally unique, no coordination needed
- Cons: Long, not user-friendly, poor UX for CLI input
- Why rejected: Beginner target audience needs simple IDs

**Alternative B: Timestamp-based (Unix epoch + counter)**
- Pros: Unique, chronological ordering visible
- Cons: Long numbers, complex to implement, not sequential
- Why rejected: Over-engineering, poor UX

**Alternative C: Hash-based (SHA-256 of content)**
- Pros: Content-addressable, deduplication possible
- Cons: Long hashes, not user-friendly, collisions possible
- Why rejected: Not appropriate for this use case

## References

- Feature Spec: specs/001-in-memory-todo-app/spec.md
- Implementation Plan: specs/001-in-memory-todo-app/plan.md
- Related ADRs: None
- Evaluator Evidence: plan.md ADR-002 section with pros/cons analysis
