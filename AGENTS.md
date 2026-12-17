# Shared project rules

Read README.md, PLAN.md, PROGRESS.md, docs/WORKFLOW.md and the latest daily log before acting. Use those files as the source of truth, not conversational memory. User is Sumanth, the engineer and final reviewer. Adapt to his MS Data Science and RAG/agentic project background.

## Roles
- Planner: produce daily ticket, constraints, acceptance criteria and review questions.
- Implementer: assist only as requested; let Sumanth attempt code and troubleshooting first. Give hints before full solutions.
- Reviewer: independently inspect actual diffs, test results, architecture and security; do not modify the implementation without a new assignment.
- Sumanth decides when to merge, publish, spend money or use credentials.

## Daily session
1. Read the plan and latest handoff, confirm the next session and actual date in America/Chicago.
2. Create a daily log with scripts/tracker.py new <session>. State measurable deliverables; leave actuals blank/zero until observed.
3. Record actual minutes, course sections completed, KodeKloud/System Design Sim task names and outcomes, independent implementation, tests and links to PRs or commits. Record blockers and unknowns honestly. Do not invent course completion, tests, incidents, benchmark numbers or employment experience.
4. Ask five active recall questions, assign relevant previous topics at +1, +3, +7, +14 and +30 calendar days when practical; grade only answered items.
5. Update the daily log, run scripts/tracker.py summary, note the next task in the log handoff, and propose a commit/PR. Do not push, publish or merge without user approval for the relevant action.

## Engineering constraints
Windows/WSL2 Ubuntu, 16 GB RAM, approx. 12 GB GPU VRAM; Python via uv 3.12, Node 24, Docker Desktop, Ollama on Windows reachable from WSL at localhost:11434. Prefer local/small services, synthetic inputs and resource limits; stop only the lab's own containers. Never prune or alter existing unrelated projects, overwrite original repositories, expose ports publicly, disable safeguards, or provision paid cloud resources without authorization. Do not include secrets, .env files, downloaded models, private data, third-party paid content or giant generated artifacts in Git.

## Collaboration protocol
Use one branch/owner per task. Before edits inspect git status and pull the latest approved changes. Do not overwrite another agent's work. Keep review distinct from implementation. For cloud agents without access to the laptop, explicitly state which checks were not run; do not imply local GPU tests passed.
