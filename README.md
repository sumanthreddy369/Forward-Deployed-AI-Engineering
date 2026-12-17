# Forward-Deployed AI Engineering

An eight-week, 48-session accelerated learning project. Target: 4 hours per session, 24 hours per week, 192 hours total. Course completion and practical mastery are separate milestones.

## Start here

- [Training plan](PLAN.md)
- [Daily progress](PROGRESS.md)
- [Shared agent operating rules](AGENTS.md)
- [Codex / Claude handoffs](docs/WORKFLOW.md)
- [Production lab](production-lab/README.md)

Run from the repository root in WSL:

```bash
python3 scripts/tracker.py new 1
python3 scripts/tracker.py summary
```

Edit the generated daily log after each session using only actual results. Run the summary command again. Review changes before committing. Repeat with the next session number; don't mark future work complete.

## Course inventory

- Ed Donner / Ligency Core, Agentic, Production, AI SDLC and AI FDE tracks.
- AI Coder is supplementary and can replace an overlapping activity where justified.
- KodeKloud Engineer and 100 Days of MLOps, System Design Sim, DSA and spaced retrieval practice.

Keep the instructor's repositories in a separate courses folder. Do not republish paid lecture materials, private datasets, customer data or private/API credentials. Commit only your own implementations, summaries, public-source references and appropriate synthetic evidence.

## GitHub

Start with a new private repository. Create a branch per assignment; open a PR, obtain independent review and merge after you approve. Codex and Claude must not concurrently edit the same working tree or branch. Pull the latest main before starting another task. See docs/WORKFLOW.md.
