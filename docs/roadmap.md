# IncidentLens — Learning and Development Roadmap

## 1. Objective

Develop IncidentLens incrementally while acquiring practical expertise in:

- AI application engineering.
- Large language models.
- Agentic AI systems.
- Full-stack software development.
- Distributed backend systems.
- AI security and evaluation.
- Production infrastructure and deployment.
- AI-assisted software engineering.

The developer has existing software engineering experience but is beginning their AI engineering journey.

The roadmap must prioritize understanding over development speed.

## 2. Learning and Development Methodology

Every milestone must follow this sequence:

1. Understand the milestone objective.
2. Learn the theoretical prerequisites.
3. Complete independent practical exercises.
4. Analyze the feature requirements.
5. Design the necessary components.
6. Implement the feature incrementally.
7. Test and evaluate the implementation.
8. Document decisions and update progress.

Do not proceed to implementation before understanding the relevant prerequisites.

Experimental learning code must remain separate from production application code.

Refer to `AGENTS.md` for detailed teaching and collaboration instructions.

## 3. Roadmap Overview

| Milestone | Focus | Estimated Duration | Weight | Cumulative % when complete |
|---|---|---|---|---|
| M00 | Project setup | 1–2 days | 5% | 5% |
| M01 | LLM fundamentals | 1 week | 9% | 14% |
| M02 | LLM application development | 1 week | 9% | 23% |
| M03 | Function calling and operational tools | 1 week | 9% | 32% |
| M04 | Agentic AI and asynchronous execution | 2 weeks | 14% | 46% |
| M05 | Embeddings and RAG | 2 weeks | 14% | 60% |
| M06 | Model Context Protocol | 1 week | 8% | 68% |
| M07 | AI evaluations | 1 week | 8% | 76% |
| M08 | Security and observability | 1 week | 8% | 84% |
| M09 | Production deployment | 1 week | 8% | 92% |
| M10 | Portfolio release | 1 week | 8% | 100% |

Weights sum to 100%. They are fixed markers for progress reporting.

The **live overall completion percentage** is stored in `docs/progress.md` (Current Development State → Overall completion). Agents must report that stored value when asked how far the project has progressed — not recalculate it.

Update `docs/progress.md` overall completion to the milestone’s cumulative % only when that milestone’s acceptance criteria are satisfied.

The estimated duration assumes approximately 12–18 hours per week.

These estimates are flexible. Completion criteria take priority over deadlines.

---

# Phase 1 — Project Foundation

## M00 — Repository and Development Environment

### Objective

Establish the project structure, development environment, documentation, and AI-assisted development workflow.

### Prerequisites

- Git and version control.
- Python virtual environments.
- Python dependency management.
- Environment variables.
- Basic repository organization.
- Markdown documentation.
- Secure credential management.
- AI coding agent configuration.

Existing knowledge should be revised only where necessary.

### Practical Tasks

- Initialize the Git repository.
- Configure Cursor for the project.
- Establish AI agent instructions.
- Configure `.gitignore`.
- Select Python dependency management tooling.
- Create a minimal Python development environment.
- Configure basic formatting, linting, and testing.
- Establish safe environment variable handling.
- Define repository conventions.

### Project Deliverables

- README.md
- AGENTS.md
- Project requirements.
- System architecture.
- Development roadmap.
- Progress tracker.
- Initial Cursor rules.
- Python development environment.
- Architecture decision record template.

### Completion Criteria

- Repository documentation is available.
- Cursor understands the project objectives and learning methodology.
- Python development environment works.
- A basic automated test executes successfully.
- Credentials and local environment files are excluded from Git.
- The next milestone is identified in the progress tracker.

Do not initialize all infrastructure services or install every proposed dependency at this stage.

---

# Phase 2 — AI Engineering Foundations

## M01 — Large Language Model Fundamentals

### Objective

Understand how large language models work and build the first AI-powered utility.

### Theoretical Prerequisites

Learn the following topics in order:

1. Artificial intelligence.
2. Machine learning.
3. Deep learning.
4. Generative AI.
5. Foundation models.
6. Large language models.
7. Natural language processing.
8. Tokens and tokenization.
9. Embeddings at a conceptual level.
10. Neural networks at a conceptual level.
11. Transformers.
12. Attention mechanism.
13. Pretraining.
14. Post-training.
15. Inference.
16. Autoregressive text generation.
17. Context windows.
18. Temperature and sampling.
19. Hallucinations.
20. Nondeterministic model outputs.
21. Reasoning and non-reasoning models.
22. Hosted and locally deployed models.
23. Model API fundamentals.
24. Token-based pricing.

Advanced mathematical implementation and model training are not required.

### Independent Practical Exercises

- Send a basic request to an LLM using Python.
- Experiment with different prompts.
- Compare repeated responses to the same input.
- Experiment with supported sampling parameters.
- Measure token consumption.
- Investigate the impact of incomplete context.
- Observe hallucinations and unsupported conclusions.
- Experiment with different context lengths.
- Compare the capabilities of different models where affordable.

### Project Development

Build a simple AI-powered log summarizer.

Create synthetic application logs containing:

- Application exceptions.
- Database errors.
- Slow requests.
- External service failures.
- Background worker failures.

Create a Python CLI that:

- Accepts an application log file.
- Sends relevant log content to an LLM.
- Generates a readable error summary.
- Identifies potentially affected components.
- Suggests possible explanations.
- Communicates missing information.

Do not introduce agent frameworks, vector databases, or complex infrastructure.

### Deliverable

Version 0.1 — AI Log Summarizer.

### Completion Criteria

The developer can:

- Explain what an LLM is.
- Explain how an LLM generates text.
- Explain tokens and context windows.
- Explain why hallucinations occur.
- Explain how model API pricing works.
- Independently call an LLM from Python.
- Build a working log summarizer.

---

## M02 — LLM Application Development

### Objective

Learn to integrate LLMs into reliable software applications.

### Prerequisites

- Completion of M01.
- Python data modeling.
- Pydantic fundamentals.
- REST API fundamentals.
- Basic database persistence.

### Theoretical Prerequisites

1. Model provider APIs and SDKs.
2. System and user messages.
3. Instruction hierarchy.
4. Prompt engineering.
5. Zero-shot prompting.
6. Few-shot prompting.
7. Prompt templates.
8. Context engineering.
9. Structured model outputs.
10. JSON Schema.
11. Output validation.
12. Streaming responses.
13. API rate limits.
14. Request timeouts.
15. Retry strategies.
16. Model-provider errors.
17. Token usage tracking.
18. Cost calculation.
19. Prompt versioning.
20. Model provider abstraction.

### Independent Practical Exercises

- Generate structured JSON responses.
- Validate responses using Pydantic.
- Handle invalid or incomplete model responses.
- Compare different prompt structures.
- Experiment with streaming.
- Simulate model API failures.
- Measure request latency and token consumption.
- Implement a small model provider wrapper.

### Project Development

Build the initial IncidentLens application.

Backend:

- Initialize FastAPI.
- Configure PostgreSQL.
- Configure database migrations.
- Define the initial Incident entity.
- Implement incident creation and retrieval.
- Create structured incident analysis schemas.
- Implement a model provider adapter.
- Implement structured AI-powered incident analysis.
- Track model usage and estimated cost.

Frontend:

- Initialize React and TypeScript.
- Create a basic application layout.
- Build an incident creation form.
- Build an incident listing page.
- Build a basic analysis report view.
- Connect the frontend to backend APIs.
- Handle loading and error states.

Use a synchronous or locally executed analysis prototype initially. Durable asynchronous execution will be introduced in M04.

### Deliverable

Version 0.2 — Structured Incident Analyzer.

### Completion Criteria

- Users can create and retrieve incidents.
- The backend can generate validated analysis results.
- AI-generated hypotheses are distinguished from observations.
- Model API failures are handled appropriately.
- The frontend can display incident analysis.
- Model usage and cost can be inspected.
- Relevant automated tests exist.

---

# Phase 3 — Tool-Enabled and Agentic AI

## M03 — Function Calling and Operational Integrations

### Objective

Enable LLMs to retrieve external information through controlled tools.

### Prerequisites

- Completion of M02.
- HTTP API integration.
- Python function interfaces.
- Structured outputs and JSON Schema.

### Theoretical Prerequisites

1. Limitations of standalone LLMs.
2. External tools and capabilities.
3. Function calling.
4. Tool definitions.
5. Tool parameter schemas.
6. Tool selection.
7. Tool argument generation.
8. Tool-call identifiers.
9. Tool execution lifecycle.
10. Returning tool results to the model.
11. Sequential and parallel tool execution.
12. Tool argument validation.
13. Tool execution errors.
14. Tool authorization.
15. Tool timeouts and result limits.
16. Read-only operational integrations.

### Operational Prerequisites

Review:

- Prometheus metrics.
- PromQL fundamentals.
- Grafana Loki.
- LogQL fundamentals.
- GitHub API.
- Deployment metadata.
- Application instrumentation.

### Independent Practical Exercises

- Define simple Python functions as model tools.
- Execute model-generated function calls.
- Return function results to the model.
- Implement a complete tool-calling loop without an agent framework.
- Handle invalid tool arguments.
- Handle unavailable tools.
- Experiment with multiple tool calls.
- Reject unauthorized tool requests.

### Project Development

Create a monitored synthetic application.

Implement operational integrations for:

- Prometheus.
- Grafana Loki.
- GitHub.

Introduce a tool execution layer responsible for:

- Tool registration.
- Argument validation.
- Permission enforcement.
- Execution.
- Response normalization.
- Error handling.
- Evidence provenance.

Initial tools should support:

- Retrieving service metrics.
- Searching application logs.
- Listing recent deployments.
- Retrieving relevant code changes.

Persist collected evidence and its source information.

### Deliverable

Version 0.3 — Tool-Enabled Incident Investigator.

### Completion Criteria

- The model can select and request appropriate tools.
- Tools retrieve relevant operational information.
- Tool arguments are validated.
- Unauthorized tool calls are rejected.
- Evidence can be inspected independently.
- The developer can explain and implement function calling without an orchestration framework.

---

## M04 — Agentic AI and Asynchronous Investigations

### Objective

Build an autonomous, bounded, and recoverable AI investigation workflow.

### Prerequisites

- Completion of M03.
- Asynchronous processing fundamentals.
- RabbitMQ and Celery fundamentals.
- Database transactions.
- Concurrency control.
- Idempotency.

### AI Theoretical Prerequisites

1. AI agents.
2. Agents versus deterministic workflows.
3. Agent autonomy.
4. Agent execution loops.
5. ReAct-style investigation.
6. Planning and task decomposition.
7. Routing.
8. Hypothesis generation.
9. Agent state.
10. Working context and persistent memory.
11. Workflow checkpointing.
12. Termination conditions.
13. Execution budgets.
14. Human-in-the-loop workflows.
15. Multi-agent architectures.
16. Agent orchestration frameworks.
17. LangGraph fundamentals.

Learn the underlying mechanisms before adopting LangGraph.

### Backend Theoretical Prerequisites

1. Long-running background tasks.
2. Message queues.
3. Producers and consumers.
4. Message acknowledgments.
5. At-least-once delivery.
6. Duplicate message handling.
7. Publisher confirmations.
8. Idempotent task execution.
9. Transactional outbox pattern.
10. Atomic task claiming.
11. Worker leases and fencing.
12. Durable workflow state.
13. Dead-letter handling.
14. Cooperative cancellation.
15. Server-Sent Events.
16. Reconnection and event replay.

### Independent Practical Exercises

- Implement a bounded agent loop using Python.
- Compare deterministic workflows with autonomous agents.
- Implement an agent that requests additional evidence dynamically.
- Introduce a maximum tool-call budget.
- Simulate insufficient evidence.
- Simulate interrupted agent execution.
- Implement a simple asynchronous background task.
- Experiment with duplicate task delivery.
- Persist task progress and recover it after restart.
- Implement a basic SSE endpoint.

### Project Development

AI investigation engine:

- Define investigation state.
- Generate initial hypotheses.
- Dynamically select investigation tools.
- Collect and persist evidence.
- Update hypotheses.
- Enforce execution limits.
- Generate structured reports.
- Support inconclusive outcomes.

Background processing:

- Introduce RabbitMQ.
- Introduce Celery workers.
- Move investigation execution outside HTTP requests.
- Implement durable job creation.
- Introduce transactional outbox dispatch.
- Implement safe task claiming.
- Handle duplicate delivery.
- Persist workflow checkpoints.
- Implement bounded retries.
- Implement cancellation and failure recovery.

Frontend:

- Build investigation history.
- Build investigation status indicators.
- Implement a real-time investigation timeline.
- Display collected evidence.
- Display final investigation reports.
- Support cancellation.
- Handle browser disconnections and event replay.

### Deliverable

Version 0.4 — Autonomous Incident Investigation Platform.

### Completion Criteria

- Investigations execute independently of HTTP requests.
- The agent dynamically selects relevant tools.
- Investigations terminate within configured limits.
- Evidence and progress are persisted.
- Duplicate task delivery does not corrupt state.
- Interrupted investigations can recover safely.
- Users can monitor progress in real time.
- The system can produce an explicitly inconclusive result.
- The developer can explain the complete asynchronous investigation lifecycle.

Start with a single agent. Introduce additional agents only if evaluations demonstrate a meaningful benefit.

---

# Phase 4 — Knowledge Retrieval and Protocol Integration

## M05 — Embeddings, Vector Search, and RAG

### Objective

Enable investigations to use relevant engineering knowledge and historical incident information.

### Prerequisites

- Completion of M04.
- Basic understanding of vectors.
- PostgreSQL fundamentals.

### Theoretical Prerequisites

1. Semantic representations.
2. Embeddings.
3. Vector dimensions.
4. Embedding models.
5. Cosine similarity.
6. Dot product.
7. Distance metrics.
8. Semantic search.
9. Keyword search.
10. Document chunking.
11. Metadata filtering.
12. Vector databases.
13. Vector indexing.
14. Approximate nearest-neighbor search.
15. Retrieval-augmented generation.
16. Document ingestion pipelines.
17. Hybrid search.
18. Reranking.
19. Grounding and citations.
20. Retrieval quality evaluation.
21. Agentic RAG.
22. Document versioning.
23. Retrieval authorization.

### Independent Practical Exercises

- Generate embeddings for sample documents.
- Store embeddings in memory.
- Calculate cosine similarity manually.
- Implement a basic semantic search.
- Compare semantic and keyword retrieval.
- Experiment with chunk sizes.
- Implement retrieval-augmented generation without a framework.
- Introduce PostgreSQL and pgvector.
- Measure retrieval quality against labeled examples.

### Project Development

Create an engineering knowledge base containing synthetic:

- Incident reports.
- Troubleshooting runbooks.
- Architecture documents.
- Known issues.
- Operational procedures.

Implement:

- Document ingestion.
- Text normalization.
- Document chunking.
- Embedding generation.
- Vector persistence.
- Metadata filtering.
- Semantic retrieval.
- Document versioning.
- Document deletion and reindexing.
- Source references.
- Workspace authorization.

Expose knowledge retrieval as an investigation tool.

Frontend development:

- Document upload.
- Knowledge base listing.
- Processing status.
- Document removal.
- Retrieved document references.

### Deliverable

Version 0.5 — Knowledge-Aware Incident Investigator.

### Completion Criteria

- Documents can be ingested and retrieved.
- Retrieved passages are relevant to investigation queries.
- Generated reports contain valid knowledge references.
- Workspace boundaries are enforced during retrieval.
- The developer can explain and implement a basic RAG pipeline.
- Historical knowledge is distinguished from current operational evidence.

---

## M06 — Model Context Protocol

### Objective

Learn standardized tool integration through MCP.

### Prerequisites

- Completion of M03 and M05.
- Function calling.
- Client-server architecture.
- Basic communication protocols.

### Theoretical Prerequisites

1. Motivation behind MCP.
2. MCP architecture.
3. MCP hosts.
4. MCP clients.
5. MCP servers.
6. JSON-RPC.
7. Tools.
8. Resources.
9. Prompts.
10. Capability discovery.
11. Connection lifecycle.
12. Standard I/O transport.
13. Streamable HTTP transport.
14. Authentication and authorization.
15. MCP security boundaries.
16. MCP versus native function calling.

### Independent Practical Exercises

- Build a minimal MCP server.
- Build a minimal MCP client.
- Discover available tools.
- Invoke a tool.
- Return structured tool responses.
- Simulate tool execution failure.
- Reject unauthorized tool access.

### Project Development

Expose existing operational adapters through MCP-compatible interfaces.

Potential MCP integrations:

- Prometheus.
- Loki.
- GitHub.
- Engineering knowledge retrieval.

Start with a single MCP server where practical.

Reuse existing integration logic.

Integrate the investigation agent with an MCP client.

Avoid creating independently deployed MCP services without a demonstrated requirement.

### Deliverable

Version 0.6 — MCP-Enabled Investigation Platform.

### Completion Criteria

- MCP tools can be discovered and invoked.
- Existing integration logic is reused.
- Tool execution failures are handled appropriately.
- Authorization boundaries remain enforced.
- The developer can independently implement and explain MCP clients and servers.

---

# Phase 5 — Production-Grade AI Engineering

## M07 — AI Evaluations and Benchmarking

### Objective

Measure and improve investigation effectiveness using reproducible evaluations.

### Prerequisites

- Completion of M04, M05, and M06.
- Automated software testing.
- Basic statistical reasoning.

### Theoretical Prerequisites

1. Traditional testing versus AI evaluations.
2. Probabilistic model behavior.
3. Ground-truth datasets.
4. Golden datasets.
5. Evaluation rubrics.
6. Deterministic evaluation.
7. Semantic evaluation.
8. LLM-as-a-judge.
9. Limitations of model-based judges.
10. Agent trajectory evaluation.
11. Tool selection accuracy.
12. Tool argument correctness.
13. Evidence groundedness.
14. Hallucination measurement.
15. Abstention evaluation.
16. Retrieval evaluation.
17. Recall@K.
18. Mean reciprocal rank.
19. Baseline comparisons.
20. Held-out evaluation datasets.
21. Evaluation reproducibility.
22. Regression testing.
23. Model and prompt comparisons.

### Independent Practical Exercises

- Create a labeled incident dataset.
- Define evaluation criteria.
- Implement deterministic evaluation checks.
- Evaluate model-generated hypotheses.
- Compare repeated executions.
- Evaluate evidence references.
- Compare different prompts and models under equivalent conditions.

### Project Development

Build an incident simulation environment.

Initial scenarios:

- Slow database queries.
- Database connection pool exhaustion.
- Cache stampedes.
- Memory leaks.
- CPU saturation.
- Faulty deployments.
- Background worker failures.
- External service timeouts.
- Multiple simultaneous symptoms.
- Insufficient evidence.

Build an automated evaluation runner.

Measure:

- Root cause identification accuracy.
- Evidence correctness.
- Citation validity.
- Unsupported conclusion rate.
- Correct abstention rate.
- Tool execution success rate.
- Investigation completion rate.
- Investigation duration.
- Model API cost.

Compare:

- Standalone LLM analysis.
- Deterministic tool-based workflows.
- Autonomous investigation agent.
- Investigation agent with RAG.

Create an evaluation dashboard and document failure cases.

### Deliverable

Version 0.7 — Evaluated Investigation Platform.

### Completion Criteria

- At least 10 reproducible incident scenarios exist.
- Evaluation results are measured rather than estimated.
- Simpler baselines are available for comparison.
- Evaluation configurations are versioned.
- Failure cases are documented.
- Changes to prompts, models, or workflows can be evaluated.
- Paid evaluations execute within controlled budgets.

Expand the dataset toward 30–50 scenarios during later development where feasible.

---

## M08 — AI Security, Observability, and Cost Optimization

### Objective

Make IncidentLens secure, observable, and financially controlled.

### Prerequisites

- Completion of M07.
- Authentication and authorization.
- Logging and monitoring.
- Application security fundamentals.

### AI Security Prerequisites

1. Direct prompt injection.
2. Indirect prompt injection.
3. Untrusted tool responses.
4. Data leakage.
5. Sensitive information redaction.
6. Tool permission enforcement.
7. Least-privilege access.
8. Input validation.
9. Output validation.
10. AI guardrails.
11. Workspace isolation.
12. Human approval.
13. AI application threat modeling.

### Observability Prerequisites

1. Logs, metrics, and traces.
2. Trace and span relationships.
3. Request correlation.
4. LLM execution tracing.
5. Tool execution tracing.
6. Token usage monitoring.
7. Model cost tracking.
8. Prompt and model version tracking.
9. Failure analysis.

### Optimization Prerequisites

1. Context management.
2. Context compression.
3. Token budgets.
4. Prompt caching.
5. Model selection.
6. Model routing.
7. Rate limiting.
8. Concurrency limits.
9. Retry and fallback strategies.
10. Cost-performance trade-offs.

### Independent Practical Exercises

- Introduce prompt injection into synthetic logs.
- Introduce malicious instructions into retrieved documents.
- Verify unauthorized tools cannot execute.
- Simulate sensitive information leakage.
- Trace a failed investigation.
- Measure token consumption across different context sizes.
- Test budget exhaustion.
- Compare model cost and investigation quality.

### Project Development

Security:

- Implement or complete authentication.
- Enforce workspace and role-based authorization.
- Enforce operational tool allowlists.
- Apply sensitive-data redaction.
- Validate evidence references.
- Implement audit logging.
- Add rate limits and investigation quotas.
- Implement security regression tests.

Observability:

- Instrument model execution.
- Instrument tool execution.
- Monitor investigation progress and failures.
- Track model usage and cost.
- Introduce Langfuse or an equivalent observability solution.
- Integrate application monitoring.

Cost control:

- Enforce per-investigation budgets.
- Limit model and tool calls.
- Restrict context size.
- Optimize expensive investigation steps using measured results.

Baseline authorization, safe tool execution, and execution budgets must be implemented in earlier milestones wherever relevant. This milestone strengthens and verifies those protections.

### Deliverable

Version 0.8 — Secure and Observable Investigation Platform.

### Completion Criteria

- Unauthorized tool calls are rejected.
- Tested prompt injection attempts cannot expand permissions.
- Sensitive information is protected.
- Investigations terminate when budgets are exhausted.
- Model and tool executions are observable.
- Investigation failures can be diagnosed using telemetry.
- Security and cost-control tests exist.

---

# Phase 6 — Full-Stack Production Delivery

## M09 — Production Deployment

### Objective

Deploy IncidentLens as a reliable, accessible, and reproducible software product.

### Prerequisites

- Completion of M08.
- Linux fundamentals.
- Docker.
- Networking.
- Cloud infrastructure.
- CI/CD.

### Theoretical Prerequisites

Review or learn:

1. Container images and containers.
2. Docker networking.
3. Docker Compose.
4. Environment configuration.
5. Reverse proxies.
6. DNS and HTTPS.
7. TLS termination.
8. Cloud virtual machines.
9. Cloud IAM.
10. Service identities.
11. Secrets management.
12. Persistent storage.
13. Database backups.
14. Database migrations.
15. Application health checks.
16. Readiness checks.
17. CI/CD pipelines.
18. Deployment strategies.
19. Rollback strategies.
20. Horizontal and vertical scaling.
21. Backpressure.
22. Connection pooling.
23. Provider concurrency limits.
24. Disaster recovery.
25. Production monitoring.

### Independent Practical Exercises

- Containerize a small application.
- Run services through Docker Compose.
- Simulate worker termination.
- Simulate database unavailability.
- Simulate duplicate background jobs.
- Test SSE reconnection.
- Configure a basic CI pipeline.
- Practice database backup and restoration.
- Verify secrets are not included in application images.

### Project Development

Frontend:

- Complete incident management workflows.
- Improve evidence visualization.
- Finalize investigation timelines.
- Complete report presentation.
- Complete knowledge base management.
- Complete evaluation dashboard.
- Improve responsiveness and accessibility.
- Handle application errors consistently.

Backend:

- Finalize API contracts.
- Complete integration tests.
- Configure database migrations.
- Implement health and readiness checks.
- Verify background processing reliability.
- Configure connection and concurrency limits.

Infrastructure:

- Create production Docker images.
- Create reproducible Docker Compose configurations.
- Configure GitHub Actions.
- Configure Google Cloud infrastructure.
- Configure reverse proxy and HTTPS.
- Configure secrets management.
- Configure persistent storage and backups.
- Configure monitoring and alerts.
- Deploy a restricted demonstration environment.
- Verify deployment and recovery procedures.

### Deliverable

Version 0.9 — Production-Deployed IncidentLens.

### Completion Criteria

- The application can run locally using documented instructions.
- The application is deployed to a restricted cloud environment.
- Users can complete an end-to-end investigation.
- HTTPS and authentication are configured.
- Internal services are not unnecessarily exposed.
- CI/CD pipelines execute successfully.
- Monitoring and logs are available.
- Backup and recovery procedures have been tested.
- Deployment costs are understood and controlled.

The initial deployment does not need enterprise-grade high availability.

---

# Phase 7 — Portfolio Release

## M10 — Final Validation and Engineering Portfolio

### Objective

Prepare IncidentLens as a credible professional portfolio project.

### Prerequisites

- Completion of M09.
- Technical documentation.
- Benchmark interpretation.
- Architecture communication.
- Software demonstration skills.

### Project Development

Complete:

- Public repository preparation.
- Final README.
- System architecture documentation.
- Architecture decision records.
- Database and API documentation.
- Deployment documentation.
- Threat model.
- Evaluation report.
- Known limitations.
- Demonstration scenarios.
- Demo screenshots.
- Short demonstration video.
- AI-assisted development case study.
- Resume-ready project description.

Expand the incident evaluation dataset where feasible.

Run the final evaluation suite using held-out scenarios.

Document:

- Measured investigation accuracy.
- Evidence quality.
- Investigation duration.
- Model API costs.
- Reliability test results.
- Important architectural trade-offs.
- Known failure cases.
- Potential future improvements.

### Deliverable

Version 1.0 — IncidentLens Portfolio Release.

### Completion Criteria

- Another developer can reproduce the application.
- The system has working demonstrations.
- Architecture decisions are documented.
- AI capabilities are supported by actual evaluation results.
- Security and reliability limitations are documented.
- No confidential data or credentials are published.
- Resume claims are supported by implemented functionality and measured outcomes.
- The developer can independently explain and defend major technical decisions.

---

# Parallel Track — AI-Assisted Software Engineering

Throughout the project, develop practical expertise in working effectively with AI coding agents.

## Topics

- AI coding agent fundamentals.
- Context engineering.
- Repository-level agent instructions.
- Cursor rules.
- Reusable agent skills.
- Requirement analysis using AI.
- AI-assisted architecture design.
- Planning and task decomposition.
- Subagents and delegation.
- MCP integrations for coding agents.
- AI-assisted implementation.
- AI-assisted code review.
- AI-assisted debugging.
- Automated test generation.
- Security review.
- AI-assisted refactoring.
- AI-assisted CI/CD.
- Verification of AI-generated code.

Apply these concepts incrementally to real development tasks.

Where appropriate, independently implement a learning exercise before delegating related work to an AI agent.

Document meaningful examples of AI-assisted development, including:

- The engineering problem.
- The context provided to the agent.
- The proposed solution.
- Human decisions and corrections.
- Verification performed.
- Actual outcomes and lessons learned.

---

# Development Constraints

Throughout the roadmap:

- Avoid premature microservices.
- Avoid unnecessary frameworks.
- Avoid unnecessary infrastructure.
- Introduce dependencies only when needed.
- Prefer simple, testable components.
- Use synthetic operational data.
- Control model API expenditure.
- Do not provision paid infrastructure without approval.
- Do not autonomously modify production infrastructure.
- Do not fabricate performance or evaluation results.

# Roadmap Maintenance

This roadmap is the source of truth for development sequencing.

The detailed implementation state must be maintained in `docs/progress.md`.

When requirements or architecture change:

1. Identify affected milestones.
2. Update prerequisites where necessary.
3. Update development tasks.
4. Update completion criteria.
5. Record the motivating decision.
6. Preserve completed milestone history.

Do not mark a milestone complete solely because code has been generated.

A milestone is complete only when its functionality, learning objectives, and acceptance criteria have been verified.