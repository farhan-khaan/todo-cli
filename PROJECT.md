# ACLI Rovo Dev Workspace

## Overview

This is a **Spec-Driven Development (SDD)** workspace for building features with Atlassian CLI (ACLI) and AI-powered development tools. It provides a structured methodology for planning, implementing, and documenting software features.

## Quick Start

### Prerequisites
- PowerShell 5.1+ (Windows) or PowerShell Core 7+ (cross-platform)
- Atlassian CLI (acli.exe) - already included
- VS Code with Claude Code extension (recommended)
- Git for version control

### Your First Feature

```powershell
# 1. Create a specification
# Use: sp.specify <feature-description>

# 2. Generate an implementation plan
# Use: sp.plan <feature-name>

# 3. Break down into tasks
# Use: sp.tasks <feature-name>

# 4. Implement with TDD
# Use: sp.implement <feature-name>
```

## Project Structure

```
acli.exe                    # Atlassian CLI executable
CLAUDE.md                   # AI agent rules and guidelines
PROJECT.md                  # This file - project overview
.clinerules                 # Claude Code custom instructions

.claude/
  commands/                 # Structured development commands
    sp.specify.md           # Create feature specifications
    sp.plan.md              # Generate implementation plans
    sp.tasks.md             # Break down into tasks
    sp.implement.md         # TDD implementation workflow
    sp.adr.md               # Architecture Decision Records
    sp.phr.md               # Prompt History Records
    ... (more commands)

.specify/
  memory/
    constitution.md         # Project principles and standards
  scripts/
    powershell/             # Automation scripts
  templates/                # Document templates

specs/                      # Feature specifications
  <feature-name>/
    spec.md                 # Requirements and user stories
    plan.md                 # Architecture and design
    tasks.md                # Actionable task breakdown

history/
  prompts/                  # Prompt History Records (PHRs)
    constitution/           # Project setup sessions
    <feature-name>/         # Feature development sessions
    general/                # General discussions
  adr/                      # Architecture Decision Records

.vscode/
  settings.json             # Claude Code context configuration
```

## Development Philosophy

### Spec-Driven Development (SDD)

We follow a structured approach to feature development:

1. **Clarify**: Understand requirements through user stories
2. **Specify**: Document what needs to be built
3. **Plan**: Design the architecture and approach
4. **Task**: Break down into small, testable units
5. **Implement**: Build using TDD (Red-Green-Refactor)
6. **Document**: Record decisions and outcomes

### Why This Approach?

- **Clarity Before Code**: Requirements are clear before implementation
- **Better Architecture**: Think through design before coding
- **Reduced Rework**: Catch issues early in planning phase
- **Knowledge Capture**: PHRs and ADRs preserve context
- **AI-Friendly**: Structured docs help AI understand intent

## Key Concepts

### Specifications (`specs/`)
Each feature has its own directory with:
- **spec.md**: User stories, requirements, success criteria
- **plan.md**: Architecture, decisions, implementation approach
- **tasks.md**: Ordered, testable tasks with acceptance criteria

### Prompt History Records (PHRs)
Automatic records of AI interactions capturing:
- User's original request
- Agent's response and actions
- Files created/modified
- Tests run
- Outcomes and learnings

Located in `history/prompts/` organized by context.

### Architecture Decision Records (ADRs)
Documentation of significant architectural decisions:
- Context and problem statement
- Decision made
- Alternatives considered
- Consequences and trade-offs

Located in `history/adr/` with sequential numbering.

## Working with Claude Code

### Context Files
Claude Code automatically reads these files for context:
- `CLAUDE.md` - Development rules and guidelines
- `.specify/memory/constitution.md` - Project principles
- `specs/**/*.md` - All feature specifications
- `history/adr/*.md` - Architecture decisions
- `.clinerules` - Custom instructions

### Best Practices
1. **Start conversations with context**: "I'm working on the [feature] feature..."
2. **Reference specs**: "According to specs/auth/spec.md..."
3. **Ask for ADRs**: "Should we document this decision as an ADR?"
4. **Request PHRs**: "Please create a PHR for this session"

## Available Commands

### Core Workflow
- **sp.specify** - Create feature specification
- **sp.plan** - Generate architecture plan
- **sp.tasks** - Break plan into tasks
- **sp.implement** - Execute TDD implementation

### Documentation
- **sp.adr** - Create Architecture Decision Record
- **sp.phr** - Create Prompt History Record
- **sp.checklist** - Generate domain-specific checklists

### Analysis & Review
- **sp.analyze** - Run project consistency analysis
- **sp.clarify** - Clarify requirements and unknowns
- **sp.reverse-engineer** - Document existing code

### Integration
- **sp.git.commit_pr** - Git operations and PR creation
- **sp.taskstoissues** - Convert tasks to Jira issues
- **sp.constitution** - Manage project governance

See `.claude/commands/` for detailed command documentation.

## Getting Help

### For Users
- Read `CLAUDE.md` for complete AI agent guidelines
- Check `.specify/memory/constitution.md` for project standards
- Review templates in `.specify/templates/` for document structure
- Ask Claude Code: "How do I [task] in this project?"

### For AI Agents
- Always read `CLAUDE.md` first
- Follow the constitution principles
- Create PHRs for significant work
- Suggest ADRs for architectural decisions
- Ask clarifying questions when unclear

## Next Steps

### Initial Setup
1. Review and customize `.specify/memory/constitution.md`
2. Configure your Atlassian CLI credentials
3. Install recommended VS Code extensions
4. Run prerequisite checks: `.specify/scripts/powershell/check-prerequisites.ps1`

### Create Your First Feature
1. Describe what you want to build
2. Use `sp.specify` to create a spec
3. Review and refine the specification
4. Use `sp.plan` to design the architecture
5. Use `sp.tasks` to break it down
6. Use `sp.implement` to build with TDD

### Learn More
- Study examples in `specs/` (once created)
- Review PHRs in `history/prompts/` to see past decisions
- Read ADRs in `history/adr/` to understand architecture

---

**Project Status**: Active Development  
**Last Updated**: 2025-01-27  
**Maintained By**: Development Team with AI Assistance
