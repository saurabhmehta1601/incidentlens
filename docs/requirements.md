# IncidentLens — Product Requirements

## 1. Product Overview

IncidentLens is an AI-powered production incident investigation platform that helps software engineers identify potential root causes of operational incidents by collecting, correlating, and analyzing evidence from multiple sources.

The platform assists engineers in making informed decisions without autonomously modifying production infrastructure.

## 2. Problem Statement

When a production incident occurs, engineers often need to manually investigate multiple systems:

- Application logs
- Infrastructure metrics
- Application performance metrics
- Deployment history
- Source code changes
- Historical incidents
- Engineering documentation
- Troubleshooting runbooks

This investigation process can be time-consuming, repetitive, and prone to human oversight.

IncidentLens aims to reduce this manual effort through automated, evidence-based investigation.

## 3. Product Objectives

- Reduce the manual effort required to investigate production incidents.
- Consolidate operational evidence from multiple data sources.
- Identify and prioritize potential root causes.
- Generate actionable, evidence-backed investigation reports.
- Provide transparency into investigation activities.
- Communicate uncertainty and limitations clearly.
- Maintain human control over production remediation.

## 4. Target Users

### Software Engineers

Investigate application failures, performance degradation, and unexpected behavior.

### Site Reliability Engineers

Investigate infrastructure incidents, service availability, and operational alerts.

### DevOps Engineers

Investigate deployment failures, configuration issues, and infrastructure problems.

### Engineering Managers

Review incident reports, historical investigations, and recurring operational issues.

## 5. User Roles

| Role | Responsibilities |
|---|---|
| Administrator | Manage users, workspaces, integrations, and configuration |
| Engineer | Create incidents, initiate investigations, review evidence, and manage investigations |
| Viewer | View authorized incidents and investigation reports |

The initial implementation may use a single workspace while maintaining clear authorization boundaries.

## 6. Core User Workflow

1. A user signs into IncidentLens.
2. The user creates an incident manually, or an external monitoring system reports an incident.
3. The user initiates an AI-powered investigation.
4. IncidentLens collects relevant operational evidence.
5. The AI investigation engine analyzes the evidence and develops hypotheses.
6. The system retrieves additional evidence where necessary.
7. The user monitors investigation progress in real time.
8. The system generates a structured investigation report.
9. The user reviews potential root causes, supporting evidence, and recommended actions.
10. The user optionally provides feedback or records the confirmed root cause.

## 7. Functional Requirements

### FR-01 — Authentication and Authorization

- Users must be able to authenticate securely.
- Users must only access resources for which they have permission.
- The system must support role-based authorization.
- Administrative operations must require appropriate privileges.
- Workspace data must be isolated.

### FR-02 — Incident Management

Users must be able to:

- Create an incident.
- View an incident.
- List and filter incidents.
- Update incident metadata.
- Review historical incidents.
- View investigations associated with an incident.

An incident should contain:

- Unique identifier
- Title
- Description
- Affected service
- Environment
- Severity
- Incident status
- Incident time range
- Creation timestamp

Incident severity levels:

- Critical
- High
- Medium
- Low

Incident lifecycle:

- Open
- Investigating
- Resolved
- Closed

Incident status must remain independent of individual AI investigation execution status.

### FR-03 — External Incident Ingestion

The system should support receiving incidents from external monitoring systems.

Requirements:

- Accept authenticated webhook requests.
- Validate incoming incident information.
- Prevent duplicate incident creation from repeated alerts.
- Associate incoming incidents with the appropriate service and environment.
- Support Prometheus Alertmanager as the initial integration.

### FR-04 — Investigation Management

Users must be able to:

- Initiate an investigation for an incident.
- Monitor investigation status.
- Cancel an active investigation.
- Review previous investigation attempts.
- Initiate a new investigation when necessary.

Investigations must execute asynchronously without requiring the user to maintain an active HTTP request.

Investigation statuses:

- Queued
- Running
- Retry Waiting
- Completed
- Inconclusive
- Failed
- Cancelled

Investigation progress and results must survive browser disconnections and application restarts.

### FR-05 — Operational Data Integrations

The system must support collecting evidence from external operational systems.

#### Metrics

Initial integration: Prometheus.

Capabilities:

- Retrieve application and infrastructure metrics.
- Query metrics within an incident time range.
- Identify unusual metric behavior.
- Compare incident metrics with relevant historical baselines.

#### Logs

Initial integration: Grafana Loki.

Capabilities:

- Retrieve application logs.
- Search for errors and relevant events.
- Filter logs by service, environment, and time range.
- Identify recurring error patterns.

#### Deployment and Source Code History

Initial integration: GitHub.

Capabilities:

- Retrieve recent commits.
- Retrieve relevant code changes.
- Retrieve available deployment information.
- Correlate deployment activity with incident timing.

All operational integrations must be read-only.

### FR-06 — AI Investigation Engine

The AI investigation engine must be capable of:

- Understanding incident context.
- Generating initial hypotheses.
- Selecting relevant investigation tools.
- Retrieving operational evidence.
- Analyzing relationships between observations.
- Revising hypotheses as new evidence becomes available.
- Identifying missing information.
- Producing a structured investigation report.

The engine must stop when:

- Sufficient evidence has been collected.
- The execution budget has been exhausted.
- The maximum execution time has been exceeded.
- The user requests cancellation.
- An unrecoverable failure occurs.

The engine must not continue indefinitely or fabricate conclusions when evidence is insufficient.

### FR-07 — Evidence Management

Every investigation must maintain a collection of relevant evidence.

Each evidence record should contain:

- Unique evidence identifier
- Investigation identifier
- Evidence source
- Retrieval timestamp
- Observation timestamp or time range
- Relevant data or excerpt
- Query or retrieval metadata

Investigation conclusions must reference relevant evidence identifiers.

The user must be able to inspect the evidence supporting or contradicting a hypothesis.

### FR-08 — Engineering Knowledge Base

The system should maintain a searchable engineering knowledge base containing:

- Historical incident reports
- Troubleshooting runbooks
- Service architecture documentation
- Known issues and resolutions
- Operational procedures

Authorized users must be able to:

- Add documents.
- View indexed documents.
- Update documents.
- Remove documents.
- Monitor document processing status.

The investigation engine should retrieve relevant knowledge and use it to support investigations.

Historical knowledge must not be treated as proof of a current incident's root cause.

### FR-09 — Investigation Reports

Each completed investigation should produce a structured report containing:

- Executive summary
- Incident description
- Affected components
- Potential root causes
- Supporting evidence
- Contradicting evidence
- Alternative explanations
- Missing information
- Uncertainty and limitations
- Recommended remediation steps
- Investigation duration

The report must distinguish between observed facts and AI-generated hypotheses.

When the available evidence is insufficient, the report must explicitly communicate that the investigation is inconclusive.

Remediation recommendations are advisory and require human judgment.

### FR-10 — Real-Time Investigation Progress

Users must be able to monitor investigation activities while an investigation is running.

The investigation timeline should display:

- Investigation started
- Tool execution started
- Tool execution completed or failed
- Evidence collected
- Hypothesis updated
- Investigation completed, failed, or cancelled

Progress events must be persisted so users can recover the timeline after reconnecting.

Display meaningful action summaries and evidence, not private model reasoning.

### FR-11 — Model Context Protocol Integration

The system should expose operational capabilities through reusable MCP-compatible integrations.

Requirements:

- Discover available tools.
- Execute authorized tools.
- Validate tool arguments.
- Handle tool execution errors.
- Restrict access to approved resources.

MCP integrations must reuse existing operational integration logic rather than duplicate it.

### FR-12 — AI Evaluation

The system must support reproducible evaluation of AI investigation performance.

Evaluation capabilities should include:

- Running predefined incident scenarios.
- Comparing investigation outcomes against known root causes.
- Evaluating evidence correctness.
- Evaluating tool selection and execution.
- Measuring unsupported conclusions.
- Measuring appropriate abstention.
- Measuring investigation duration and cost.
- Comparing different models, prompts, and investigation strategies.

Evaluation results must represent actual measured outcomes.

### FR-13 — AI Observability

The system must record relevant AI execution information, including:

- Model provider and model version
- Prompt version
- Model request duration
- Token consumption
- Estimated or reported API cost
- Tool execution duration
- Tool execution errors
- Investigation execution status
- Retry attempts

Sensitive information must not be exposed through observability systems.

### FR-14 — User Feedback

Users should be able to:

- Rate investigation usefulness.
- Record a confirmed root cause.
- Identify incorrect hypotheses.
- Provide investigation feedback.

Feedback may be used to improve future investigation strategies and evaluations.

## 8. Frontend Requirements

### Login Page

- Authentication form or identity-provider sign-in.
- Authentication error handling.
- Session expiration handling.

### Incident Dashboard

- Incident listing.
- Search and filtering.
- Severity indicators.
- Incident status indicators.
- Incident creation.
- Navigation to incident details.

### Incident Details Page

- Incident metadata.
- Investigation history.
- Start investigation action.
- Investigation status.

### Investigation Details Page

- Real-time investigation timeline.
- Tool execution summaries.
- Collected evidence.
- Investigation progress.
- Cancellation action.
- Final investigation report.

### Knowledge Base Page

- Document listing.
- Document ingestion.
- Processing status.
- Document removal.

### Evaluation Dashboard

- Evaluation results.
- Root cause identification accuracy.
- Evidence correctness.
- Investigation duration.
- API cost.
- Comparison between investigation strategies.

All relevant screens must handle loading, empty, error, and success states.

## 9. Non-Functional Requirements

### NFR-01 — Performance

- Incident creation and investigation initiation should respond promptly.
- Long-running investigations must execute asynchronously.
- External requests must have bounded execution times.
- Large operational datasets must be filtered or summarized before model consumption.

### NFR-02 — Scalability

- Support multiple concurrent investigations within configured resource limits.
- Allow API and investigation processing capacity to scale independently.
- Limit concurrency according to infrastructure and model-provider capacity.
- Prevent uncontrolled resource consumption.

### NFR-03 — Reliability

- Persist investigation state and collected evidence.
- Support safe recovery from interrupted investigations.
- Handle temporary integration and model-provider failures.
- Prevent duplicate execution from causing inconsistent state.
- Use bounded retry strategies.
- Provide meaningful failure information.

### NFR-04 — Security

- Authenticate users and external integrations.
- Enforce authorization on protected resources.
- Apply least-privilege access.
- Protect credentials and sensitive operational information.
- Validate user input and tool arguments.
- Treat retrieved information as untrusted data.
- Defend against prompt injection and unauthorized tool execution.
- Prevent unauthorized access across workspaces.

### NFR-05 — Maintainability

- Maintain clear component responsibilities.
- Separate business logic from infrastructure integrations.
- Use explicit interfaces where appropriate.
- Maintain automated tests.
- Document significant architectural decisions.
- Avoid unnecessary dependencies and abstractions.

### NFR-06 — Observability

The system must provide visibility into:

- API requests and errors
- Background task execution
- Queue health
- Database connectivity
- Investigation execution
- External integration failures
- LLM usage and costs

### NFR-07 — Cost Control

- Configure model execution budgets.
- Limit tool calls and model requests per investigation.
- Restrict investigation execution time.
- Monitor model API expenditure.
- Avoid uncontrolled evaluation execution.

### NFR-08 — Usability

- Provide a responsive and accessible interface.
- Communicate investigation progress clearly.
- Make evidence and conclusions easy to inspect.
- Provide actionable error messages.
- Clearly communicate uncertainty.

### NFR-09 — Deployability

- Support reproducible local development.
- Support containerized deployment.
- Maintain separate environment configurations.
- Support automated testing and deployment.
- Provide health and readiness checks.
- Document backup and recovery procedures.

## 10. MVP Scope and Priorities

### P0 — Essential Capabilities

- Authentication and authorization
- Manual incident creation
- Incident dashboard
- Asynchronous investigations
- LLM integration
- Metrics, logs, and deployment integrations
- Single-agent investigation workflow
- Evidence management
- Structured investigation reports
- Real-time investigation progress
- Basic evaluation framework
- Production demonstration deployment

### P1 — Extended Capabilities

- Automated incident ingestion
- Engineering knowledge base and RAG
- MCP integrations
- Advanced investigation recovery
- AI observability dashboard
- Comprehensive evaluation framework
- User feedback
- Advanced security and cost controls

Baseline security, bounded execution, authorization, and cost protection are mandatory from the beginning. P1 refers to additional enhancements.

### P2 — Optional Future Enhancements

- Multiple specialized investigation agents
- Additional monitoring integrations
- Multiple LLM providers
- Advanced organizational administration
- Incident trend analysis
- More sophisticated retrieval and reranking

P2 functionality should only be introduced when justified by actual requirements or evaluation results.

## 11. Out of Scope

The following capabilities are excluded from the initial release:

- Autonomous production remediation
- Arbitrary shell command execution
- Unrestricted database queries
- Automatic infrastructure modifications
- Training custom foundation models
- Replacing existing monitoring platforms
- Enterprise-grade high-availability infrastructure
- Kubernetes-based deployment
- Unapproved access to real production systems

## 12. Data and Privacy Requirements

- Use synthetic operational data during initial development.
- Never use proprietary company data without explicit authorization.
- Remove credentials and sensitive information from logs and documents before model consumption.
- Restrict external AI provider access to approved data.
- Maintain appropriate retention and deletion mechanisms.
- Never publish confidential information in the public repository or demonstration environment.

## 13. MVP Acceptance Criteria

The initial end-to-end release is considered successful when:

- A user can authenticate and create an incident.
- An investigation can be initiated asynchronously.
- The AI engine can collect relevant operational evidence.
- The user can monitor investigation progress.
- The system can generate an evidence-backed report.
- The system can explicitly abstain when evidence is insufficient.
- Invalid or unauthorized tool calls are rejected.
- Interrupted investigations are handled without corrupting persisted state.
- The application has automated tests.
- AI performance can be measured using reproducible incident scenarios.
- The application can be deployed and accessed through a restricted demonstration environment.
- Another developer can reproduce the application locally using documented instructions.

## 14. Success Metrics

The following metrics should be measured during development:

| Metric | Purpose |
|---|---|
| Root cause identification accuracy | Measure diagnostic effectiveness |
| Evidence correctness | Measure support for generated conclusions |
| Unsupported conclusion rate | Measure hallucination-related failures |
| Correct abstention rate | Measure behavior under insufficient evidence |
| Tool execution success rate | Measure integration reliability |
| Investigation duration | Measure execution efficiency |
| Cost per investigation | Measure financial efficiency |
| Investigation completion rate | Measure system reliability |
| User feedback | Measure practical usefulness |

Establish numerical performance targets after measuring initial baselines.

## 15. Requirement Management

This document is the source of truth for product requirements.

When requirements change:

1. Document the proposed change.
2. Explain the problem motivating the change.
3. Evaluate its impact on architecture and development scope.
4. Discuss significant changes with the developer.
5. Update the relevant requirements and acceptance criteria.
6. Update affected architecture and roadmap documents.

Do not introduce functionality outside the agreed scope without justification.