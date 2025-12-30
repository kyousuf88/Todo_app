# ADR-004: Error Handling Strategy

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together (e.g., "Frontend Stack" not separate ADRs for framework, styling, deployment).

- **Status:** Accepted
- **Date:** 2025-12-30
- **Feature:** In-Memory Console Todo Application
- **Context:** Need to handle errors gracefully without exposing stack traces. Users should receive helpful error messages that guide them to resolution.

<!-- Significance checklist (ALL must be true to justify this ADR)
     1) Impact: Long-term consequence for architecture/platform/security?
     2) Alternatives: Multiple viable options considered with tradeoffs?
     3) Scope: Cross-cutting concern (not an isolated detail)?
     If any are false, prefer capturing as a PHR note instead of an ADR. -->

## Decision

Layered error handling with domain exceptions caught by CLI handlers and converted to user-friendly messages.

**Error Taxonomy:**

| Error Type | Source | Handling | Message Style |
|------------|--------|----------|---------------|
| ValidationError | Domain | Caught in CLI | "Error: Title cannot be empty" |
| TodoNotFoundError | Domain | Caught in CLI | "Error: Todo N not found. Use 'todo list' to see available IDs." |
| ParseError | CLI (argparse) | argparse default | argparse default messages |
| Unexpected | All | Catch-all handler | "An unexpected error occurred" |

**Error Message Guidelines:**
- User-friendly: No technical jargon or stack traces
- Actionable: Suggest next steps when possible
- Consistent: Always start with "Error: "
- Guidance: Include helpful hints for resolution

## Consequences

### Positive

- User-friendly: No confusing stack traces shown to users
- Consistent: Uniform error message format across commands
- Actionable: Messages guide users toward resolution
- Testable: Error scenarios can be unit tested
- Secure: No internal implementation details leaked

### Negative

- Domain exceptions may need to carry more context
- Error message strings must be maintained in handlers
- Catch-all for unexpected errors may hide bugs during development
- Balancing helpfulness vs. verbosity requires judgment

## Alternatives Considered

**Alternative A: Let exceptions propagate with tracebacks**
- Pros: Developers see full context for debugging
- Cons: User-facing, confusing for non-developers, poor UX
- Why rejected: Violates error handling policy (no stack traces)

**Alternative B: Return error codes + generic messages**
- Pros: Simple, no exception handling complexity
- Cons: Less informative, harder to debug, cryptic for users
- Why rejected: Fails user-friendly requirement

**Alternative C: Detailed structured errors with recovery suggestions**
- Pros: Comprehensive, helpful, professional
- Cons: More implementation effort, may be overkill for simple app
- Why rejected: Current approach is sufficient for Phase I scope

## References

- Feature Spec: specs/001-in-memory-todo-app/spec.md
- Implementation Plan: specs/001-in-memory-todo-app/plan.md
- Related ADRs: None
- Evaluator Evidence: plan.md ADR-004 section with error taxonomy and message guidelines
