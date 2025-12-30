# Project Specifications

This directory contains feature specifications following the Spec-Driven Development (SDD) methodology.

## Structure

Each feature gets its own subdirectory with:
- `spec.md` - Feature requirements and user stories
- `plan.md` - Architecture and implementation plan
- `tasks.md` - Actionable, testable tasks

## Creating New Features

Use the commands in `.claude/commands/` to create features:

1. **Specify**: `sp.specify` - Create feature specification
2. **Plan**: `sp.plan` - Generate implementation plan
3. **Tasks**: `sp.tasks` - Break down into tasks
4. **Implement**: `sp.implement` - Execute with TDD

## Example

```
specs/
  user-authentication/
    spec.md
    plan.md
    tasks.md
```

See templates in `.specify/templates/` for detailed structure.
