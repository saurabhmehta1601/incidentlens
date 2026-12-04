# IncidentLens — System Architecture

## 1. Purpose

This document describes the proposed architecture of IncidentLens, including its components, responsibilities, communication mechanisms, data flow, and deployment strategy.

The architecture is designed to support incremental development while demonstrating practical AI engineering, full-stack development, distributed task processing, and production engineering.

All architectural decisions remain subject to refinement as the project evolves.

## 2. Architectural Goals

- Maintain clear separation of concerns.
- Support reliable, asynchronous incident investigations.
- Enable independent scaling of API and investigation processing.
- Ensure investigation state survives application failures.
- Support evidence-based AI reasoning.
- Maintain secure operational integrations.
- Provide visibility into system behavior and AI execution.
- Enable reproducible development and production deployment.
- Keep the architecture manageable for a solo developer.

## 3. Architectural Style

IncidentLens will initially follow a modular monolith architecture with independently running background workers.

The application will maintain a single backend codebase organized into modules with clearly defined responsibilities.

The API server, background workers, and supporting infrastructure will run as separate processes or containers.

### Rationale

- Reduced development and operational complexity.
- Clear logical component boundaries.
- Shared domain models and business logic.
- Independent scaling of API and background processing.
- Easier local development and testing.
- Ability to extract services later if justified.

Microservices will not be introduced without a demonstrated requirement.

## 4. High-Level Architecture

```mermaid
flowchart TD
    User[User] --> Frontend[React Frontend]
    Frontend <-->|HTTPS REST and SSE| Gateway[Reverse Proxy]
    Gateway --> API[FastAPI Backend]

    Alertmanager[Alertmanager] -->|Webhook| API
    API --> DB[(PostgreSQL)]
    API --> Cache[(Redis or Valkey - Optional)]

    Dispatcher[Outbox Dispatcher] --> DB
    Dispatcher --> Broker[RabbitMQ]
    Broker --> Worker[Celery Worker]

    Worker --> DB
    Worker --> Agent[AI Investigation Engine]

    Agent --> LLM[LLM Provider]
    Agent --> Tools[Tool Execution Layer]

    Tools --> Metrics[Prometheus]
    Tools --> Logs[Loki]
    Tools --> GitHub[GitHub API]
    Tools --> Knowledge[Knowledge Retrieval]

    Knowledge --> DB

    API --> Observability[Observability Platform]
    Worker --> Observability
    Agent --> Observability
```

MCP integrations may be introduced between the tool execution layer and operational data sources during a later development milestone.

## 5. Technology Stack

| Component | Proposed Technology |
|---|---|
| Frontend | React, TypeScript, Vite |
| Server State Management | TanStack Query |
| Backend | Python, FastAPI |
| Data Validation | Pydantic |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Primary Database | PostgreSQL |
| Vector Search | pgvector |
| Message Broker | RabbitMQ |
| Background Workers | Celery |
| Cache | Redis or Valkey, optional |
| AI Integration | Hosted LLM Provider SDK |
| Agent Orchestration | Custom implementation, followed by LangGraph if justified |
| Tool Integration | MCP Python SDK |
| Metrics | Prometheus |
| Logs | Grafana Loki |
| Monitoring Dashboards | Grafana |
| AI Observability | Langfuse or equivalent |
| Authentication | Managed identity provider |
| Reverse Proxy | NGINX |
| Containerization | Docker |
| Local Infrastructure | Docker Compose |
| Cloud Infrastructure | Google Cloud Platform |
| CI/CD | GitHub Actions |
| Backend Testing | pytest |
| Frontend Testing | Vitest, Playwright |

Technologies should be introduced only when required by the corresponding development milestone.

## 6. System Components

### 6.1 Frontend Application

The frontend provides the user-facing interface for IncidentLens.

Responsibilities:

- User authentication interface.
- Incident creation and management.
- Incident dashboard and filtering.
- Investigation initiation and cancellation.
- Real-time investigation progress.
- Evidence visualization.
- Investigation report presentation.
- Knowledge base management.
- Evaluation results visualization.
- User feedback collection.

Communication:

- REST APIs for resource retrieval and mutations.
- Server-Sent Events for investigation progress.
- HTTPS for all production communication.

The frontend must not communicate directly with databases, message brokers, or LLM providers.

### 6.2 Reverse Proxy

The reverse proxy provides the public entry point to the application.

Responsibilities:

- Route requests to the appropriate application component.
- Serve frontend static assets where appropriate.
- Forward backend API requests.
- Support HTTPS termination when applicable.
- Support SSE connections.
- Apply appropriate request size and connection limits.

The reverse proxy must not contain application-specific business logic.

### 6.3 Backend API

The backend API is responsible for managing application resources and coordinating user operations.

Responsibilities:

- Authenticate and authorize requests.
- Validate incoming data.
- Manage incidents and investigations.
- Initiate asynchronous investigation jobs.
- Retrieve investigation status and results.
- Provide evidence and report APIs.
- Manage knowledge base documents.
- Receive authenticated external webhooks.
- Expose investigation progress through SSE.

The backend API must not execute long-running AI investigations within HTTP request handlers.

### 6.4 Application Services

Application services implement business use cases.

Initial services may include:

| Service | Responsibility |
|---|---|
| IncidentService | Incident creation and lifecycle management |
| InvestigationService | Investigation initiation, cancellation, and lifecycle management |
| EvidenceService | Evidence collection and retrieval |
| KnowledgeService | Document ingestion and management |
| EvaluationService | AI evaluation execution and results |
| AuthorizationService | Resource-level permission enforcement |

Application services coordinate domain logic, repositories, and infrastructure interfaces.

They should remain independent of HTTP-specific implementation details.

### 6.5 Repository Layer

The repository layer provides controlled access to persistent application data.

Responsibilities:

- Persist domain entities.
- Retrieve application records.
- Execute database queries.
- Support transaction boundaries.
- Provide workspace-scoped data access.
- Implement atomic updates where necessary.

Business decisions should remain in application services or domain components rather than repositories.

### 6.6 PostgreSQL Database

PostgreSQL acts as the durable source of truth.

Responsibilities:

- Store users and workspace memberships.
- Store incidents and investigations.
- Store investigation events.
- Store collected evidence.
- Store investigation reports.
- Store workflow checkpoints.
- Store knowledge base documents and embeddings.
- Store evaluation results.
- Store task dispatch records.

Redis and RabbitMQ must not be the sole storage locations for critical investigation state.

### 6.7 Outbox Dispatcher

The outbox dispatcher ensures that investigation jobs can be reliably published to RabbitMQ.

When an investigation is created, the application stores the investigation and an associated outbox record within the same database transaction.

The dispatcher subsequently publishes the job to RabbitMQ.

Responsibilities:

- Retrieve pending outbox records.
- Publish investigation job identifiers.
- Verify broker acceptance using publisher confirmations.
- Record successful publication.
- Retry failed publication attempts.

Duplicate publication must be tolerated through idempotent worker behavior.

This component addresses consistency problems between database transactions and message publication.

It may be introduced after the initial background processing implementation.

### 6.8 RabbitMQ Message Broker

RabbitMQ transports background jobs between producers and workers.

Responsibilities:

- Queue investigation jobs.
- Deliver jobs to available workers.
- Support message acknowledgments.
- Support retry and dead-letter strategies.
- Enable asynchronous communication.
- Provide workload buffering.

Messages should contain identifiers and minimal execution metadata rather than large operational datasets.

RabbitMQ does not own investigation business logic.

### 6.9 Celery Background Workers

Background workers execute long-running operations independently of the backend API.

Responsibilities:

- Consume investigation jobs.
- Execute AI investigation workflows.
- Collect operational evidence.
- Persist investigation progress.
- Generate investigation reports.
- Execute document ingestion tasks.
- Execute evaluation jobs where appropriate.
- Handle bounded retries and recoverable failures.

Workers must tolerate duplicate message delivery.

Investigation execution should use durable state, atomic job claiming, and appropriate concurrency control.

### 6.10 AI Investigation Engine

The AI investigation engine coordinates evidence-based incident analysis.

Responsibilities:

- Understand incident context.
- Generate initial hypotheses.
- Determine relevant evidence requirements.
- Select appropriate investigation tools.
- Analyze retrieved evidence.
- Revise hypotheses.
- Determine whether further investigation is needed.
- Generate structured investigation reports.
- Communicate uncertainty and missing information.

The engine must operate within externally enforced execution limits.

It must not directly execute unauthorized operations or modify production infrastructure.

The initial implementation should use a single agent.

### 6.11 Model Provider Adapter

The model provider adapter encapsulates communication with external LLM providers.

Responsibilities:

- Submit model requests.
- Configure supported model parameters.
- Process structured responses.
- Process tool-call requests.
- Track token consumption and execution cost.
- Handle provider-specific errors.
- Enforce request timeouts and retry policies.

The investigation engine should depend on a defined model interface rather than provider-specific implementation details.

Start with a single provider. Introduce additional providers only when justified.

### 6.12 Tool Execution Layer

The tool execution layer provides controlled access to external operational capabilities.

Responsibilities:

- Register available investigation tools.
- Validate tool arguments.
- Verify resource authorization.
- Execute approved operations.
- Enforce timeouts and result-size limits.
- Normalize tool responses.
- Persist evidence and provenance.
- Handle tool failures.
- Record execution metadata.

The LLM may request tool execution, but the application determines whether that request is permitted.

### 6.13 Operational Integrations

#### Prometheus Integration

Responsible for retrieving application and infrastructure metrics.

Examples:

- API latency.
- Error rates.
- CPU utilization.
- Memory utilization.
- Database connection usage.
- Background worker metrics.

#### Loki Integration

Responsible for retrieving relevant application logs.

Capabilities include service filtering, time-range filtering, error searches, and bounded log retrieval.

#### GitHub Integration

Responsible for retrieving approved repository information.

Capabilities include commit history, code differences, and available deployment metadata.

All integrations must use read-only permissions and restrict access to approved resources.

### 6.14 Model Context Protocol

MCP provides a standardized mechanism through which AI applications discover and invoke external capabilities.

IncidentLens may expose operational integration adapters through MCP servers.

The MCP layer must reuse existing integration logic.

Responsibilities:

- Advertise available tools.
- Support tool discovery.
- Validate tool invocation requests.
- Return structured tool responses.
- Maintain appropriate connection and security boundaries.

MCP should be introduced only after understanding and implementing basic tool calling.

### 6.15 Knowledge Base and RAG

The knowledge subsystem provides relevant engineering context to the investigation engine.

Responsibilities:

- Ingest approved engineering documents.
- Normalize document content.
- Split documents into meaningful chunks.
- Generate embeddings.
- Store document chunks and embeddings.
- Retrieve relevant passages.
- Preserve document references and metadata.
- Support document updates and removal.

Knowledge sources include:

- Troubleshooting runbooks.
- Historical incidents.
- Service architecture documentation.
- Known issues.
- Engineering procedures.

PostgreSQL with pgvector will serve as the initial vector storage solution.

Retrieved knowledge must be treated as contextual evidence, not definitive proof of a current incident.

### 6.16 Authentication and Authorization

Authentication establishes user identity.

Authorization determines which operations and resources the authenticated user may access.

Responsibilities:

- Validate user identity.
- Establish secure sessions.
- Enforce workspace boundaries.
- Enforce role-based permissions.
- Authorize resource-level operations.
- Authorize operational tool execution.
- Protect administrative functionality.

Authentication may use a managed identity provider.

Authorization rules remain under the application's control.

### 6.17 Cache Layer

Redis or Valkey may be introduced when justified.

Potential responsibilities:

- Cache frequently accessed data.
- Support distributed rate limiting.
- Coordinate temporary application state.
- Reduce repeated database queries.

The cache is optional and must not become the sole source of critical application state.

### 6.18 Observability Platform

The observability platform provides visibility into infrastructure, backend, worker, and AI execution behavior.

Responsibilities:

- Application metrics.
- Structured logging.
- Distributed tracing.
- Queue monitoring.
- Database monitoring.
- Investigation execution monitoring.
- Model token and cost tracking.
- Tool execution monitoring.
- Error and failure analysis.

Prometheus, Grafana, Loki, and Langfuse are proposed starting technologies.

Sensitive information must be excluded or redacted from telemetry.

## 7. Component Communication

| Source | Destination | Mechanism |
|---|---|---|
| Frontend | Backend API | HTTPS REST |
| Backend API | Frontend | Server-Sent Events |
| Alertmanager | Backend API | Authenticated HTTP webhook |
| Backend API | PostgreSQL | Database connection |
| Outbox Dispatcher | RabbitMQ | AMQP |
| RabbitMQ | Celery Worker | AMQP |
| Celery Worker | Investigation Engine | Python interface |
| Investigation Engine | Model Adapter | Python interface |
| Model Adapter | LLM Provider | HTTPS |
| Investigation Engine | Tool Layer | Python interface |
| MCP Client | MCP Server | Standard I/O or Streamable HTTP |
| Operational Adapters | External Systems | Approved APIs |
| Knowledge Service | PostgreSQL | SQL and vector queries |

Prefer in-process communication between components within the same process.

Introduce network boundaries only when they provide a clear architectural benefit.

## 8. Core Investigation Workflow

```mermaid
sequenceDiagram
    actor User
    participant UI as Frontend
    participant API as Backend API
    participant DB as PostgreSQL
    participant Dispatcher as Outbox Dispatcher
    participant MQ as RabbitMQ
    participant Worker as Celery Worker
    participant Agent as AI Engine

    User->>UI: Start investigation
    UI->>API: POST investigation
    API->>DB: Create investigation and outbox record
    DB-->>API: Transaction committed
    API-->>UI: 202 Accepted + investigation ID

    Dispatcher->>DB: Retrieve pending outbox
    Dispatcher->>MQ: Publish investigation job
    MQ-->>Dispatcher: Publisher confirmation
    Dispatcher->>DB: Mark outbox published

    MQ->>Worker: Deliver job
    Worker->>DB: Claim investigation
    Worker->>Agent: Execute investigation

    loop Bounded investigation steps
        Agent->>Agent: Select and execute approved tools
        Agent->>DB: Persist evidence and progress
    end

    Agent-->>Worker: Structured report
    Worker->>DB: Save report and final status
    Worker-->>MQ: Acknowledge job

    UI->>API: Retrieve report
    API->>DB: Read report
    API-->>UI: Investigation result
```

Throughout execution, the frontend can subscribe to persisted investigation events through an SSE endpoint.

## 9. AI Investigation Workflow

```mermaid
flowchart TD
    A[Load Incident Context] --> B[Generate Initial Hypotheses]
    B --> C[Select Investigation Tool]
    C --> D[Validate Tool Request]
    D --> E[Execute Approved Tool]
    E --> F[Persist Evidence]
    F --> G[Analyze Evidence]
    G --> H{Stop Condition Met?}
    H -->|No| C
    H -->|Yes| I[Generate Structured Report]
    I --> J[Validate Evidence References]
    J --> K[Persist Final Result]
```

Stop conditions include:

- Sufficient supporting evidence.
- Insufficient available evidence.
- Maximum tool-call limit.
- Maximum model-call limit.
- Execution time limit.
- Cost budget exhaustion.
- User cancellation.
- Unrecoverable execution failure.

Execution limits must be enforced by application code rather than relying exclusively on model instructions.

## 10. Knowledge Ingestion Workflow

```mermaid
flowchart LR
    A[Document Upload] --> B[Validate Document]
    B --> C[Extract and Normalize Text]
    C --> D[Chunk Content]
    D --> E[Generate Embeddings]
    E --> F[(PostgreSQL + pgvector)]
```

During investigation:

1. The investigation engine identifies a knowledge requirement.
2. The retrieval component generates or processes a search query.
3. Relevant document chunks are retrieved.
4. Workspace and service authorization filters are applied during retrieval.
5. Retrieved passages and references are provided to the investigation engine.
6. Relevant references are included in the final report.

## 11. Data Architecture

The initial domain entities include:

| Entity | Responsibility |
|---|---|
| User | Application user identity |
| Workspace | Organizational resource boundary |
| Membership | User roles within a workspace |
| Incident | Operational incident information |
| Investigation | Individual investigation execution |
| InvestigationEvent | Persisted investigation progress |
| Evidence | Operational observations and provenance |
| ToolExecution | Tool invocation metadata |
| InvestigationReport | Final structured investigation outcome |
| Document | Engineering knowledge source |
| DocumentChunk | Searchable document content and embeddings |
| EvaluationRun | AI evaluation execution |
| EvaluationResult | Individual scenario result |
| OutboxRecord | Durable message publication request |

### Entity Relationships

```mermaid
erDiagram
    USER ||--o{ MEMBERSHIP : has
    WORKSPACE ||--o{ MEMBERSHIP : contains
    WORKSPACE ||--o{ INCIDENT : owns
    WORKSPACE ||--o{ DOCUMENT : owns

    INCIDENT ||--o{ INVESTIGATION : has
    INVESTIGATION ||--o{ INVESTIGATION_EVENT : produces
    INVESTIGATION ||--o{ EVIDENCE : collects
    INVESTIGATION ||--o{ TOOL_EXECUTION : executes
    INVESTIGATION ||--o| INVESTIGATION_REPORT : generates
    INVESTIGATION ||--o{ OUTBOX_RECORD : dispatches

    DOCUMENT ||--o{ DOCUMENT_CHUNK : contains
    EVALUATION_RUN ||--o{ EVALUATION_RESULT : contains
```

Detailed schemas, indexes, constraints, and migration strategies will be defined in the implementation design document.

## 12. Investigation State Management

```mermaid
stateDiagram-v2
    [*] --> Queued
    Queued --> Running
    Queued --> Cancelled
    Running --> RetryWaiting
    RetryWaiting --> Running
    RetryWaiting --> Failed
    RetryWaiting --> Cancelled
    Running --> Completed
    Running --> Inconclusive
    Running --> Failed
    Running --> Cancelled
    Completed --> [*]
    Inconclusive --> [*]
    Failed --> [*]
    Cancelled --> [*]
```

Requirements:

- Persist investigation state in PostgreSQL.
- Validate lifecycle transitions.
- Prevent stale workers from overwriting newer state.
- Persist checkpoints at appropriate workflow boundaries.
- Support cooperative cancellation.
- Treat completed, failed, inconclusive, and cancelled states as terminal.
- Create a new investigation record for a new investigation attempt.

## 13. Reliability Architecture

The system must assume that failures can occur at any external or process boundary.

Potential failure scenarios include:

- Worker process termination.
- Duplicate message delivery.
- RabbitMQ unavailability.
- Database connection failure.
- LLM API rate limiting.
- External integration timeout.
- Invalid model output.
- Browser disconnection.
- Application restart.

Reliability mechanisms include:

- Durable investigation state.
- Transactional outbox.
- Idempotent background processing.
- Atomic job claiming.
- Worker leases and fencing where required.
- Bounded retries with backoff.
- Dead-letter handling.
- Workflow checkpointing.
- External request timeouts.
- Structured failure reporting.
- Persisted investigation events.

Message delivery should be treated as at-least-once.

Exactly-once external model execution must not be assumed.

## 14. Security Architecture

Security must be enforced at application and infrastructure boundaries.

### Application Security

- Authentication and authorization.
- Workspace-scoped resource access.
- Input validation.
- Secure session management.
- Rate limiting.
- Audit logging.
- Appropriate CSRF protection.

### AI Security

- Treat logs, documents, and tool results as untrusted data.
- Defend against direct and indirect prompt injection.
- Validate model-generated tool arguments.
- Enforce tool permissions outside the LLM.
- Restrict available tools.
- Prevent arbitrary command execution.
- Redact sensitive operational data.
- Validate generated reports.

### Infrastructure Security

- Store secrets outside source code.
- Restrict public network exposure.
- Use HTTPS.
- Apply least-privilege service identities.
- Restrict database, broker, and MCP access.
- Maintain separate environment credentials.

The system must not autonomously execute production remediation.

## 15. Scalability Strategy

The initial architecture targets a low-traffic portfolio deployment.

Potential scaling strategies include:

- Horizontally scaling backend API instances.
- Increasing background worker capacity independently.
- Separating queues by workload type.
- Limiting concurrent investigations.
- Applying per-workspace quotas.
- Introducing caching where measurements justify it.
- Optimizing database indexes and connection pools.
- Implementing model-provider concurrency limits.
- Applying backpressure when the system reaches configured capacity.

Scaling decisions must be based on observed bottlenecks rather than assumptions.

## 16. Production Deployment Architecture

The initial production demonstration may use a single Google Cloud Compute Engine VM.

```mermaid
flowchart TD
    Internet[Internet] --> Proxy[HTTPS Reverse Proxy]

    subgraph GCP[Google Cloud Environment]
        subgraph VM[Compute Engine VM]
            Proxy --> UI[Frontend Container]
            Proxy --> API[FastAPI Container]
            API --> DB[(PostgreSQL)]
            Dispatcher[Outbox Dispatcher] --> DB
            Dispatcher --> MQ[RabbitMQ]
            MQ --> Worker[Celery Worker]
            Worker --> DB
            Worker --> Agent[AI Engine]
        end
    end

    Agent --> LLM[External LLM Provider]
    Agent --> Operational[Approved Operational Data Sources]
```

A managed PostgreSQL database may be used if the budget permits.

Supporting monitoring services may run locally, on the same VM where resources permit, or on separate infrastructure.

The initial single-VM architecture is not highly available.

Future improvements may include independently hosted API and worker services, managed databases, additional replicas, and dedicated monitoring infrastructure.

## 17. Development Environments

### Local

- Docker Compose.
- Synthetic incidents.
- Local databases and message broker.
- Mocked or real LLM calls depending on the learning exercise.

### Staging

- Isolated configuration and credentials.
- Integration tests.
- Deployment validation.
- Synthetic incident smoke tests.

### Production

- Restricted demonstration environment.
- HTTPS.
- Secure configuration.
- Persistent storage.
- Monitoring.
- Budget controls.
- Backup and recovery procedures.

## 18. CI/CD Architecture

The proposed deployment pipeline includes:

1. Code changes submitted through Git.
2. Formatting and linting checks.
3. Static type checking.
4. Unit tests.
5. Integration tests.
6. Frontend build and tests.
7. Container image creation.
8. Security checks.
9. Container image publication.
10. Staging deployment.
11. Database migrations.
12. Smoke tests.
13. Approved production deployment.
14. Post-deployment monitoring.

Paid model evaluations should be executed under controlled budgets rather than automatically running expensive evaluation suites on every commit.

## 19. Architectural Decisions

Significant architectural decisions must be documented in `docs/decisions/`.

Initial proposed decisions:

- Modular monolith instead of microservices.
- PostgreSQL as the durable source of truth.
- RabbitMQ and Celery for asynchronous processing.
- SSE instead of WebSockets for one-directional progress updates.
- Single-agent architecture before multi-agent orchestration.
- Provider SDK integration before agent frameworks.
- pgvector before introducing a separate vector database.
- Read-only operational tools.
- Explicit evidence references and abstention.
- Containerized local and production environments.

Each decision should document its context, alternatives, rationale, and consequences.

## 20. Incremental Architecture Development

Do not implement the complete architecture at the beginning.

Introduce components in the following order:

1. Python-based LLM experiments.
2. Structured incident analysis.
3. Backend API and database persistence.
4. Minimal frontend application.
5. Tool calling and operational integrations.
6. Background processing.
7. Bounded agentic investigation.
8. Durable state and real-time progress.
9. Knowledge retrieval and RAG.
10. MCP integrations.
11. Evaluation framework.
12. Security and observability improvements.
13. Production deployment.
14. Portfolio documentation and benchmarking.

The learning roadmap defines the prerequisites and completion criteria for each development milestone.

## 21. Architecture Maintenance

This document describes the current proposed system architecture.

Whenever an architectural decision changes:

- Explain the motivating requirement or problem.
- Evaluate alternative approaches.
- Discuss significant changes with the developer.
- Record the decision and trade-offs.
- Update affected components and interfaces.
- Update the relevant roadmap and implementation documents.

Never describe proposed functionality as implemented functionality.