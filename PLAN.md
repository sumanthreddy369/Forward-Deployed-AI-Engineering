# 8-week parallel training plan

Start on the actual first training day. Six sessions weekly, one flexible rest/catch-up day; 48 planned sessions, 192 hours (72 Udemy, 24 KodeKloud, 24 design, 48 lab, 12 DSA, 12 recall). The approximately 104 hours of primary course videos do not fit in 72 classroom hours at normal speed with every exercise, so use targeted skips only after demonstrating mastery, faster playback where useful, and carry unfinished work forward. AI Coder is an optional replacement for overlapping lessons, not a seventh daily block.

## Four-hour session

| Activity | Minutes |
|---|---:|
| Complementary Udemy track 1 | 45 |
| Complementary Udemy track 2 | 45 |
| KodeKloud Engineer / MLOps | 30 |
| System Design Sim / design theory | 30 |
| Virtual production lab | 60 |
| DSA | 15 |
| Active recall and spaced revision | 15 |
| Total | 240 |

## Roadmap (practice targets, not claims of completed Udemy lectures)

| Week | Parallel courses | Lab outcome | Acceptance evidence |
|---|---|---|---|
| 1 | Core, Agentic, Production, SDLC | Build a minimal AI service skeleton and baseline | Architecture note, health endpoint, tests, one successful local inference |
| 2 | Core, Agentic, Production, SDLC | Add RAG, database, agent and UI basics | Retrieval evaluation, API integration tests, Docker smoke test |
| 3 | Core, Agentic, Production, SDLC, FDE | Improve retrieval, MCP and durable orchestration | Golden test set, tool contract, retry/crash scenario |
| 4 | Production, FDE, Core, SDLC | CI, security and infrastructure design | Passing CI, Terraform plan or local equivalent, scoped access design |
| 5 | FDE, Agentic, Core, Production | Distributed design, cache, queue and backpressure | Capacity estimate, benchmark, failure/retry demonstration |
| 6 | FDE, Production, SDLC | MLOps and lightweight Kubernetes | Versioned model evidence, deployment plan/manifest, rollback test |
| 7 | FDE, Production, SDLC | Observability and performance | Metrics, trace, k6 or equivalent load-test results and SLO |
| 8 | All tracks as needed | Operational readiness and interview defense | Incident drill/postmortem, final architecture, demo, interview assessment |

Use the daily prompts in docs/SESSIONS.json as suggested priorities, selecting the next actual course lecture in that track based on progress rather than assuming an exact lecture order. Start FDE in week 3. Keep KodeKloud and System Design practice parallel all eight weeks.

## Weekly review
- Actual minutes vs target, course lessons completed, practical tickets and evidence.
- Unfinished items remain open. Replan if needed rather than rushing exercises.
- Explain an architecture and trade-off from memory; attempt one coding interview problem independently.
- Record retrieval-practice results and add new review dates.
- Record all simulated results as simulations and distinguish them from real production/customer experience.
