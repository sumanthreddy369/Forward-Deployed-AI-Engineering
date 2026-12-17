# Session 01 — Week 1

Date: 2026-12-17
Status: planned
Actual minutes: 0

## Planned activities (240 minutes)

| Activity | Planned minutes | Actual result / evidence |
|---|---:|---|
| Udemy: Core (`llm_engineering`): setup diagnostics, then week1/day1 on the Ollama route. Proposed; confirm your actual position | 45 | |
| Udemy: Production (`production`): week1/day1, the FastAPI app run locally; Vercel deploy optional. Proposed; confirm your actual position | 45 | |
| KodeKloud Engineer: next Linux task (record the exact task name) | 30 | |
| System Design Sim: intro scenario, or on paper the lifecycle of one LLM API request (DNS → TLS → app → model server → GPU) | 30 | |
| Production lab: Architecture inventory and requirements, ticket AIA-001 | 60 | |
| DSA: LeetCode 1 Two Sum (brute force, then hash map; state complexity first) | 15 | |
| Active recall and revision | 15 | |

## Today's production ticket
- Objective: Architecture inventory and requirements
- Ticket: [AIA-001](../production-lab/tickets/AIA-001.md) (design only, no code)
- Acceptance criteria: AC-1 to AC-8 in the ticket
- Codex coordination: [FDE-SYNC-001](../docs/HANDOFF.md)
- My independent attempt:
- Test commands and observed results:
- PR/commit link (if available):

## Learning and review
- New concepts:
- Recall questions and actual answers (closed-book; answers left blank until given):
  1. Why does an LLM chat API use a list of role-tagged messages instead of one prompt string?
     Answer:
  2. Why choose Ollama's OpenAI-compatible endpoint over its native one, or the reverse?
     Answer:
  3. Explain 422 vs. 503 vs. 504 to a non-engineer customer.
     Answer:
  4. What does uvicorn do that FastAPI itself does not?
     Answer:
  5. Why does a hash map turn Two Sum from O(n²) into O(n), and what does it cost in space?
     Answer:
- Correctness / uncertainty:
- Review dates for today's concepts: +1: 2026-12-18, +3: 2026-12-20, +7: 2026-12-24, +14: 2026-12-31, +30: 2027-01-16

## Actual blockers and next-day handoff
- Unfinished tasks:
- Review findings:
- Next action: Session 02, FastAPI health endpoint and tests, implementing the AIA-001 API contract
