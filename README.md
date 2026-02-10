# ACLI Rovo Dev Workspace 🚀

> A Spec-Driven Development workspace powered by AI for building features with clarity, quality, and confidence.

## What is This?

This workspace uses **Spec-Driven Development (SDD)** - a structured methodology that combines:
- 📝 Clear specifications before coding
- 🏗️ Architecture planning with AI assistance
- ✅ Test-Driven Development (TDD)
- 📚 Automatic documentation of decisions
- 🤖 AI agents that follow project standards

## 🚀 Quick Start - CLI Application

**New! Standalone CLI Task Manager** - Manage tasks directly from the command line!

### Quick CLI Start
```bash
cd backend
python cli_app.py
```

This launches an interactive menu where you can manage all your tasks without starting the API server.

### CLI Command Examples
```bash
# Add a task
python cli_app.py add "Complete project" -p high

# List all tasks
python cli_app.py list

# Complete a task
python cli_app.py complete <task-id>

# View statistics
python cli_app.py stats
```

📚 **Documentation:**
- [Quick Start Guide](QUICKSTART_CLI.md) - Get started in 3 steps
- [Full CLI Documentation](backend/CLI_README.md) - Complete guide with all features
- [Project Summary](CLI_PROJECT_COMPLETE.md) - Overview of the CLI project

## Quick Start (API/Web)

### 1. Open in VS Code with Claude Code

```bash
code .
```

Make sure you have the **Claude for VS Code** extension installed.

### 2. Claude Code Will Automatically Read:
- ✅ `CLAUDE.md` - AI development rules
- ✅ `.specify/memory/constitution.md` - Project standards  
- ✅ `specs/**/*.md` - Feature specifications
- ✅ `history/adr/*.md` - Architecture decisions
- ✅ `.clinerules` - Custom instructions

### 3. Start a Conversation

Ask Claude Code to help you:
- "Create a new feature for user authentication"
- "Explain the project structure and workflow"
- "Review the example todo app specification"
- "Help me implement the next task in the backlog"

## Project Structure

```
📁 Root
├── 📄 README.md                  ← You are here
├── 📄 PROJECT.md                 ← Detailed project overview
├── 📄 CLAUDE.md                  ← AI agent rules & guidelines
├── 📄 .clinerules                ← Claude Code instructions
├── 🔧 acli.exe                   ← Atlassian CLI tool
│
├── 📁 .claude/commands/          ← Development commands
│   ├── sp.specify.md             ← Create specifications
│   ├── sp.plan.md                ← Generate plans
│   ├── sp.tasks.md               ← Break into tasks
│   ├── sp.implement.md           ← TDD implementation
│   └── ... (more commands)
│
├── 📁 .specify/                  ← Framework & automation
│   ├── memory/
│   │   └── constitution.md       ← Project principles ⭐
│   ├── scripts/powershell/       ← Helper scripts
│   └── templates/                ← Document templates
│
├── 📁 specs/                     ← Feature specifications
│   ├── README.md
│   └── example-todo-app/         ← Example feature
│       └── spec.md
│
├── 📁 history/                   ← Project memory
│   ├── prompts/                  ← AI interaction records
│   │   ├── constitution/
│   │   ├── general/
│   │   └── <feature>/
│   └── adr/                      ← Architecture decisions
│
└── 📁 .vscode/
    └── settings.json             ← Claude Code config
```

## Development Workflow

### The SDD Process

```
1. CLARIFY     → Ask questions, understand requirements
   ↓
2. SPECIFY     → Write spec.md with user stories
   ↓
3. PLAN        → Design architecture in plan.md
   ↓
4. TASKS       → Break into testable tasks in tasks.md
   ↓
5. IMPLEMENT   → Build with TDD (Red-Green-Refactor)
   ↓
6. DOCUMENT    → Create PHRs and ADRs
```

### Example: Building a Feature

**Step 1: Specify**
```
User: "I need a feature that sends email notifications"
Claude: [asks clarifying questions]
Result: specs/email-notifications/spec.md created
```

**Step 2: Plan**
```
User: "Generate an implementation plan"
Claude: [analyzes spec, designs architecture]
Result: specs/email-notifications/plan.md created
```

**Step 3: Tasks**
```
User: "Break this into tasks"
Claude: [creates ordered, testable tasks]
Result: specs/email-notifications/tasks.md created
```

**Step 4: Implement**
```
User: "Let's implement task 1"
Claude: [writes tests first, then implementation]
Result: Code + tests written following TDD
```

## Key Commands

| Command | Purpose | Example |
|---------|---------|---------|
| `sp.specify` | Create feature spec | "Create spec for user auth" |
| `sp.plan` | Generate architecture plan | "Plan the user auth feature" |
| `sp.tasks` | Break into tasks | "Create tasks for user auth" |
| `sp.implement` | TDD implementation | "Implement task 1" |
| `sp.adr` | Document architecture decision | "Create ADR for database choice" |
| `sp.phr` | Record AI session | "Create PHR for this session" |
| `sp.analyze` | Check project consistency | "Analyze the codebase" |

## Key Concepts

### 📋 Specifications (specs/)
Every feature starts with a spec that includes:
- User stories with priorities (P1, P2, P3)
- Functional requirements (FR-001, FR-002...)
- Success criteria (SC-001, SC-002...)
- Edge cases and constraints

### 🏗️ Architecture Plans (specs/*/plan.md)
Technical design before implementation:
- Technology choices
- Component architecture
- Data models
- API contracts
- Risk analysis

### ✅ Task Breakdown (specs/*/tasks.md)
Ordered, testable tasks:
- Dependencies clearly marked
- Test cases for each task
- Acceptance criteria
- TDD approach (Red-Green-Refactor)

### 📝 Prompt History Records (history/prompts/)
Automatic records of AI sessions:
- User's original request
- Agent's response
- Files modified
- Tests run
- Outcomes

### 🎯 Architecture Decision Records (history/adr/)
Significant decisions documented:
- Context and problem
- Decision made
- Alternatives considered
- Consequences

## Constitution

This project follows principles defined in `.specify/memory/constitution.md`:

1. **Spec-Driven Development** - Requirements first, code second
2. **Test-Driven Development** - Tests before implementation
3. **Documentation as Code** - ADRs, PHRs, inline docs
4. **Small Incremental Changes** - Minimize blast radius
5. **Explicit Over Implicit** - Clear, understandable code
6. **Human-in-the-Loop** - AI asks when uncertain

## Working with Claude Code

### Best Practices

✅ **DO:**
- Reference specs: "According to specs/auth/spec.md..."
- Ask for ADRs: "Should we document this decision?"
- Request PHRs: "Create a PHR for this session"
- Provide context: "I'm working on the email feature..."

❌ **DON'T:**
- Jump to implementation without a spec
- Make architectural decisions without discussion
- Skip tests (TDD is mandatory)
- Ignore the constitution

### Example Prompts

**Starting a new feature:**
```
"I want to build a feature that allows users to export their data to CSV.
Let's start by creating a specification."
```

**Continuing work:**
```
"I'm working on the data-export feature. We're at the implementation phase.
Let's implement the next task using TDD."
```

**Seeking guidance:**
```
"What's the recommended way to handle authentication in this project?
Check the constitution and any existing ADRs."
```

## Examples

### Example Feature: Todo App

Check out `specs/example-todo-app/spec.md` to see:
- How to write user stories with priorities
- Proper functional requirements structure
- Success criteria that are measurable
- Edge cases to consider

This example demonstrates the complete SDD workflow.

## Resources

### For Developers
- 📖 **[PROJECT.md](PROJECT.md)** - Comprehensive project guide
- 📋 **[CLAUDE.md](CLAUDE.md)** - AI agent rules and workflow
- ⚖️ **[constitution.md](.specify/memory/constitution.md)** - Project principles

### For AI Agents
- Start with `CLAUDE.md` for complete guidelines
- Follow the constitution for quality standards
- Create PHRs for all significant work
- Suggest ADRs for architectural decisions

### Templates
All document templates are in `.specify/templates/`:
- `spec-template.md` - Feature specifications
- `plan-template.md` - Architecture plans
- `tasks-template.md` - Task breakdowns
- `adr-template.md` - Architecture decisions
- `phr-template.prompt.md` - Prompt records

## Prerequisites

- **PowerShell** 5.1+ or PowerShell Core 7+
- **VS Code** with Claude Code extension
- **Git** for version control
- **Atlassian CLI** (acli.exe included)

## Getting Help

### Common Questions

**Q: How do I start a new feature?**  
A: Ask Claude Code: "Create a spec for [your feature]"

**Q: Where do I find past decisions?**  
A: Check `history/adr/` for architecture decisions and `history/prompts/` for development sessions

**Q: What if I don't know the requirements?**  
A: That's perfect! The `sp.clarify` command helps you ask the right questions

**Q: Can I skip the spec and just code?**  
A: Not in this project. Specs ensure we build the right thing. They're quick to write and save time later.

### Need More Context?

1. Read **[PROJECT.md](PROJECT.md)** for detailed overview
2. Review **[constitution.md](.specify/memory/constitution.md)** for standards
3. Study the example in **[specs/example-todo-app/](specs/example-todo-app/)**
4. Ask Claude Code for help!

## Contributing

This workspace follows strict quality standards:

1. ✅ Every feature must have a spec
2. ✅ Every implementation must have tests (TDD)
3. ✅ Architectural decisions must be documented (ADRs)
4. ✅ AI sessions should create PHRs
5. ✅ Code must follow constitution principles

## License

[Add your license here]

---

**Ready to build?** Open this workspace in VS Code with Claude Code and say:  
*"Hello! I'd like to understand this project and create my first feature."*

🚀 **Happy Spec-Driven Development!**
#   t o d o - c l i - p h a s e - I I I - t o - V  
 