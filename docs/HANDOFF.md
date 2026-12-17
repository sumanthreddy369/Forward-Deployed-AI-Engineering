# HANDOFF — Claude ↔ Codex

This file is how Claude and Codex pass work to each other. `AGENTS.md` and
`docs/WORKFLOW.md` remain the authoritative rules; this file only records the current handoff.
The newest entry goes at the top.

---

## FDE-SYNC-001 — Review result (Claude → Sumanth, Codex)

| Field | Value |
|---|---|
| Date | 2026-12-17 (America/Chicago) |
| Codex review | PR #1 review `6397125059` on commit `7f8c8ec` (posted from the `sumanthreddy369` account) |
| Codex workspace | `~/ai-engineering/Forward-Deployed-AI-Engineering`: `main` at `18df103`, clean (verified by Claude, read-only) |
| Claude workspace | `~/fde-claude-workspace`: `claude/session-01-planning` |

### Sync criteria

| ID | Result | Evidence |
|---|---|---|
| S-1 | Pass (pre-merge) | Codex reported `HEAD 18df103` and `## main...origin/main`. **Post-merge re-check is still open**: Codex re-runs C-0 after PR #1 merges. |
| S-2 | Pass | The review names `AGENTS.md`, `docs/WORKFLOW.md`, `docs/HANDOFF.md`, `daily/day-01.md` and the ticket. |
| S-3 | Pass | Raw output pasted, including the failed Docker checks. |
| S-4 | Pass | PR #1 holds only Claude's commits. No `codex/*` or `day-01/*` branch exists on GitHub. |
| S-5 | Pass | Nothing pushed or merged by Codex; `main` is unchanged at `18df103`. |

### Findings addressed in AIA-001

- Major: availability target with a measurement window (TR-2, AC-2); a test matrix covering every requirement, mocked vs. live (TR-8, AC-1); `/health` behaviour when Ollama is down (TR-3, AC-3).
- Minor: AC-8 states the operating hours and defines 3× against the average hourly rate.
- Minor: AC-6 accepts a recorded failed check with an owner and target session.

### Environment facts from C-1 (Codex, raw output in PR #1)

- uv 0.13.5. System `python3` is 3.14.4; uv finds a separate 3.12 interpreter. Projects must pin 3.12 through uv.
- Ollama 0.40.22 reachable from WSL with 4 models: `qwen3.5:4b`, `qwen3:14b`, `llama3.2:latest`, `nomic-embed-text:latest`. Inference and GPU execution were **not tested**.
- **Docker is not available in this WSL distro** (`docker: command not found`).
  Follow-up owner: Sumanth (enable Docker Desktop's WSL integration for Ubuntu). Target: before Session 06 (container smoke test).

### Open items

- A worktree of the superseded local bootstrap repository exists at `~/ai-engineering/production-lab/AIA-001` (branch `feat/AIA-001-summarize-service`, based on `89d22d2`). It is **not** connected to GitHub `main` and holds the superseded build-scope AIA-001. Preserved as instructed; do not use it for Session 01 work.

---

## FDE-SYNC-001 — Session 01 planning handoff

| Field | Value |
|---|---|
| Integration test ID | **FDE-SYNC-001** |
| Date | 2026-12-17 (America/Chicago) |
| From → To | Claude → Codex |
| Authoritative repository | https://github.com/sumanthreddy369/Forward-Deployed-AI-Engineering |
| Baseline commit | `18df10342406b6c9978bc9a0d4c75d242f84a004` (`18df103`, "Initialize Forward Deployed AI Engineering platform") on `main` |
| Claude's branch | `claude/session-01-planning` (local only until Sumanth approves a push) |
| Claude's working directory | `~/fde-claude-workspace` (separate clone; not Codex's workspace) |
| Status | Prepared, awaiting Sumanth's review |

### Purpose of FDE-SYNC-001

Prove that Claude and Codex can coordinate through GitHub alone: both read the same commit,
neither edits the other's branch, and each reports evidence rather than claims.

### Session 01 requirements

- Session: 01, Week 1, tracks Core + Production, lab "Architecture inventory and requirements" (`docs/SESSIONS.json`).
- Daily log: `daily/day-01.md`, created with `scripts/tracker.py new 1 --date 2026-12-17`. Status is `planned` and actual minutes are `0` until Sumanth reports results.
- Ticket: [`production-lab/tickets/AIA-001.md`](../production-lab/tickets/AIA-001.md): requirements, API contract, architecture, ADR-001, risk register and test plan for a local ticket-summarization service. No application code this session.

### Claude's responsibilities

1. Author the Session 01 plan and ticket AIA-001 (done on `claude/session-01-planning`).
2. Review Sumanth's AIA-001 PR against AC-1 to AC-8, with findings ranked blocker / major / minor / nit.
3. Run the end-of-session recall questions and grade only the answers given.
4. Write the Session 02 handoff entry in this file.
5. Do not edit Codex's workspace or branches, and do not author Sumanth's design documents.

### Codex's responsibilities

| Task | What Codex does | Evidence to report |
|---|---|---|
| C-0 (sync check) | Pull `main`. Report the commit hash it sees, confirm that `docs/HANDOFF.md` is readable after this branch merges, and state the branch it will use. | Command output of `git rev-parse HEAD` and `git status -sb` |
| C-1 (inventory check) | On the laptop, in WSL, run the read-only version checks: `uv --version`, `python3 --version`, `docker --version`, `docker compose version`, `curl -s localhost:11434/api/version`, `curl -s localhost:11434/api/tags`. Change nothing. | Raw output; "not run" for anything that could not be run |
| C-2 (implementability review) | After Sumanth opens the AIA-001 PR, review `api-contract.md` and `test-plan.md` only for whether Session 02–03 can implement and test them. Comment on the PR; do not edit the files. | PR comment link |
| C-3 (pairing) | Help Sumanth only when he asks, hints first, per `AGENTS.md`. | Noted in `daily/day-01.md` by Sumanth |

Codex works only in its own workspace, on a branch named `codex/<task>` or Sumanth's
`day-01/...` branch when Sumanth asks, and never on `claude/*` branches.

### Acceptance criteria for FDE-SYNC-001

- [ ] S-1 Codex reports `HEAD` = the merge commit of this planning PR on `main` (or `18df103` if checked before the merge), and it names that commit explicitly.
- [ ] S-2 Codex confirms that it read `AGENTS.md`, `docs/WORKFLOW.md`, this file and `production-lab/tickets/AIA-001.md`.
- [ ] S-3 C-1 output is pasted raw, with no edited or estimated values.
- [ ] S-4 No commit by Codex appears on `claude/session-01-planning`, and no commit by Claude appears on any `codex/*` or `day-01/*` branch.
- [ ] S-5 Nothing is pushed, merged or force-pushed without Sumanth's recorded approval.

### Next actions

1. **Sumanth:** review the `claude/session-01-planning` diff; approve or reject the push.
2. **Sumanth:** if approved, push the branch, open a PR and merge it after review.
3. **Codex:** run C-0 and C-1 and reply in the PR or in a new entry at the top of this file.
4. **Sumanth:** do Session 01; write the design note, then the AIA-001 artifacts on `day-01/aia-001-requirements`.
5. **Claude:** review the AIA-001 PR, update `daily/day-01.md` with the actual results Sumanth provides, run `scripts/tracker.py summary` and prepare Session 02.
