# Production lab

Start with a NEW sandbox service (or a separately authorized copy of Journey RAG). Never modify the original production codebase or reuse customer data. This directory is deliberately empty of application code: implement incrementally as a learning exercise.

Week 1: requirements, architecture diagram, FastAPI health endpoint and local Ollama integration.
Then expand selectively according to PLAN.md. Prefer existing Docker images with isolated project-specific volumes and ports. Run only the necessary services for an assignment on a 16 GB laptop. Use synthetic traffic and logs. Every failure injection must target the lab only.

For each feature: specify acceptance criteria, write tests, benchmark if relevant, review, document, and track a commit/PR. Save incident reports and runbooks here when actually produced.
