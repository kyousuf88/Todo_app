# ADR-005: Project Module Layout

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-12-30
- **Feature:** In-Memory Console Todo Application
- **Context:** Need a clear project structure that follows Python conventions, enables clean separation of concerns, and is navigable for beginners.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

Flat structure under `/src` with domain/cli subpackages:

```
src/
├── __init__.py              # Makes src a package
├── __main__.py              # Entry point for 'python -m src'
├── main.py                  # CLI dispatcher and repository instantiation
├── domain/
│   ├── __init__.py          # Exports Todo, Repository, Exception
│   ├── todo.py              # Todo dataclass
│   ├── repository.py        # InMemoryTodoRepository
│   └── exceptions.py        # TodoNotFoundError
└── cli/
    ├── __init__.py          # Exports handlers and parser
    ├── parser.py            # ArgumentParser configuration
    └── handlers.py          # Command handler functions
```

**Key Conventions:**
- `__init__.py` files make directories packages
- `__main__.py` enables `python -m src` execution
- Domain package exports core abstractions
- CLI package exports public interface

## Consequences

### Positive

- Follows Python project conventions
- Clear separation of concerns (domain vs CLI)
- Easy to navigate for beginners
- Scalable if Phase II adds features (e.g., persistence, web UI)
- Explicit package structure enables clean imports
- Matches constitution requirement ("clean Python project conventions under /src")

### Negative

- More files than a single-script approach
- Requires understanding of Python packages
- Initial setup takes longer than monolithic script
- Import paths require maintenance

## Alternatives Considered

**Alternative A: Single-file monolithic (app.py)**
- Pros: Simple, single file to edit, no import complexity
- Cons: No separation, hard to test, becomes unwieldy
- Why rejected: Violates constitution (no single-script implementations)

**Alternative B: Deeper nesting (src/core/entities/, src/core/services/, src/ui/cli/)**
- Pros: More granular organization for large projects
- Cons: Excessive nesting for small project, harder to navigate
- Why rejected: Over-engineering, violates simplicity principle

**Alternative C: No packages (flat files under src/)**
- Pros: Simpler imports
- Cons: Cannot have sub-packages, violates Python conventions
- Why rejected: Doesn't enable clean domain/cli separation

## References

- Feature Spec: specs/001-in-memory-todo-app/spec.md
- Implementation Plan: specs/001-in-memory-todo-app/plan.md
- Related ADRs: ADR-003 (Domain-CLI Boundary)
- Evaluator Evidence: plan.md ADR-005 section with rationale and import structure
