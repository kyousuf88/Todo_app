# ADR-003: Domain-CLI Separation Boundary

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-12-30
- **Feature:** In-Memory Console Todo Application
- **Context:** Need clean separation between business logic and user interaction. The application must be testable and potentially extensible to other interfaces in future phases.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

Strict layered architecture with Domain Layer and CLI Layer having well-defined boundaries.

**Domain Layer** (`src/domain/`):
- Contains: Todo entity, TodoRepository, TodoNotFoundError
- Responsibilities: Store todos, apply business rules, validate inputs, generate IDs, raise exceptions
- Constraints: Must NOT know about CLI, format output, or handle sys.argv

**CLI Layer** (`src/cli/`):
- Contains: Argument parser, command handlers
- Responsibilities: Parse arguments, call domain APIs, format results, catch exceptions, display output
- Constraints: Must NOT implement business logic or validate domain rules

**Interface Contract**:
- Domain layer returns Todo objects and raises exceptions
- CLI layer catches exceptions and formats user-friendly messages
- Domain never imports from CLI; CLI imports from Domain

## Consequences

### Positive

- Testability: Domain logic can be unit tested without CLI
- Separation of concerns: Business rules isolated from presentation
- Extensibility: Domain layer could be reused with different interfaces
- Clarity: Clear responsibility boundaries prevent code bloat
- Maintainability: Changes to UI don't affect business logic
- Team workflow: Domain and CLI can be developed independently

### Negative

- Additional abstraction layer increases code volume
- Requires discipline to maintain boundaries
- May feel over-engineered for a simple CLI application
- Import management requires careful attention

## Alternatives Considered

**Alternative A: Single-file monolithic**
- Pros: Simple, fewer files, direct function calls
- Cons: Hard to test, no separation, becomes unwieldy as features grow
- Why rejected: Violates constitution requirement for clean code structure

**Alternative B: Domain-Application-Interface (DDD-lite)**
- Pros: More formal boundaries, explicit use cases layer
- Cons: Over-engineering for simple CRUD app, excessive abstraction
- Why rejected: Adds complexity without benefit for Phase I scope

## References

- Feature Spec: specs/001-in-memory-todo-app/spec.md
- Implementation Plan: specs/001-in-memory-todo-app/plan.md
- Related ADRs: None
- Evaluator Evidence: plan.md ADR-003 section with boundary rules and implementation pattern
