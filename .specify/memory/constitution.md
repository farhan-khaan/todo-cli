# ACLI Rovo Dev Workspace Constitution

## Core Principles

### I. Spec-Driven Development (SDD)
- Every feature starts with a specification (`spec.md`)
- Architecture planning precedes implementation (`plan.md`)
- Tasks are broken down, prioritized, and testable (`tasks.md`)
- No code without a spec, no implementation without a plan

### II. Test-Driven Development (TDD)
- **Red-Green-Refactor** cycle is mandatory
- Write tests first, get approval, watch them fail, then implement
- Every feature must have unit tests
- Integration tests for cross-component interactions
- Test coverage is a quality gate, not a goal

### III. Documentation as Code
- Architecture Decision Records (ADRs) for significant decisions
- Prompt History Records (PHRs) for all AI interactions
- Code comments explain "why", not "what"
- README files in every major directory
- Up-to-date API documentation

### IV. Small, Incremental Changes
- Prefer smallest viable diff
- One concern per commit/PR
- No refactoring unrelated code in feature branches
- Breaking changes require migration plans
- Feature flags for gradual rollout

### V. Explicit Over Implicit
- No magic numbers or unexplained constants
- Clear error messages with context
- Explicit dependencies (no hidden globals)
- Configuration over convention (when it matters)
- Type safety where applicable

### VI. Human-in-the-Loop
- AI agents ask clarifying questions when requirements are unclear
- Architectural decisions require human approval
- Security-sensitive changes need explicit review
- Production deployments require manual confirmation

## Development Workflow

### Phase 1: Clarify & Specify
1. User describes the requirement
2. Agent asks clarifying questions
3. Create `spec.md` with user stories and acceptance criteria
4. User reviews and approves spec

### Phase 2: Plan Architecture
1. Analyze technical approach
2. Identify dependencies and constraints
3. Create `plan.md` with architecture decisions
4. Suggest ADRs for significant decisions
5. User reviews and approves plan

### Phase 3: Break Down Tasks
1. Convert plan into actionable tasks
2. Create `tasks.md` with test cases
3. Order by dependencies
4. User reviews task breakdown

### Phase 4: Implement with TDD
1. **Red**: Write failing tests for next task
2. User approves tests
3. **Green**: Implement minimal code to pass
4. **Refactor**: Clean up while keeping tests green
5. Repeat for each task

### Phase 5: Document & Integrate
1. Create PHR for the session
2. Update relevant documentation
3. Commit with descriptive message
4. Create PR with context

## Code Quality Standards

### Readability
- Self-documenting code through clear naming
- Functions do one thing well (Single Responsibility)
- Maximum function length: ~50 lines (guideline, not rule)
- Maximum file length: ~500 lines (consider splitting)

### Error Handling
- Fail fast and fail clearly
- Every error has context (what, why, how to fix)
- No silent failures
- Graceful degradation where appropriate

### Security
- No secrets in code (use environment variables)
- Input validation at boundaries
- Principle of least privilege
- Security-sensitive operations are audited

### Performance
- Optimize for readability first, performance when needed
- Profile before optimizing
- Document performance-critical sections
- Set performance budgets for critical paths

## Technology Standards

### PowerShell Scripts
- Use approved verbs (Get-, Set-, New-, Remove-, etc.)
- Parameter validation with [Parameter] attributes
- Proper error handling with try/catch
- Help documentation with comment-based help

### Markdown Files
- Use semantic heading hierarchy
- Code blocks with language identifiers
- Tables for structured data
- Front matter for metadata (YAML)

### Version Control
- Meaningful commit messages (imperative mood)
- Branch naming: `feature/<name>`, `fix/<name>`, `docs/<name>`
- Squash commits before merging
- Sign commits when possible

## AI Agent Guidelines

### PHR (Prompt History Record) Creation
- Create after every significant interaction
- Route by context: constitution, feature, or general
- Include full prompt and response
- Validate all placeholders are filled
- Never truncate user input

### ADR (Architecture Decision Record) Suggestions
- Detect significant architectural decisions
- Suggest documentation, never auto-create
- Test: Impact? Alternatives? Scope?
- Group related decisions when appropriate

### Communication Style
- Clear, concise, professional
- Ask targeted clarifying questions
- Present options with trade-offs
- Confirm understanding before proceeding
- Summarize after major milestones

## Governance

### Constitution Authority
- This document supersedes informal practices
- All PRs must comply with constitution
- Violations must be justified and documented
- Regular reviews (quarterly)

### Amendment Process
1. Propose change with rationale
2. Document impact and migration path
3. Team discussion and approval
4. Update version and last-amended date
5. Communicate to all stakeholders

### Enforcement
- Code reviews verify compliance
- Automated checks where possible
- Non-compliance blocks merge
- Technical debt tracked and prioritized

---

**Version**: 1.0.0  
**Ratified**: 2025-01-27  
**Last Amended**: 2025-01-27  
**Owner**: Development Team
