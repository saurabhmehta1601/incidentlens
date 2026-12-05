# IncidentLens

**AI-powered production incident investigation platform.**

## Overview

IncidentLens is a full-stack, AI-powered application designed to help software engineers investigate production incidents, identify potential root causes, and make informed decisions using operational evidence.

The platform integrates with infrastructure monitoring systems, application logs, deployment history, and engineering knowledge bases to automate parts of the incident investigation process.

## Problem Statement

Investigating production incidents often requires engineers to manually analyze information across multiple systems, including:

- Application logs
- Infrastructure and application metrics
- Deployment history and code changes
- Historical incident reports
- Engineering documentation and troubleshooting runbooks

This process can be time-consuming, repetitive, and difficult to coordinate.

IncidentLens aims to simplify this process through intelligent, evidence-based investigation.

## Core Features

The following features are planned:

- Incident creation and management
- Autonomous AI-powered incident investigation
- Integration with operational monitoring systems
- Evidence collection and correlation
- Potential root cause identification
- Retrieval-augmented generation (RAG)
- Model Context Protocol (MCP) integrations
- Real-time investigation progress
- Structured investigation reports
- Evidence-backed remediation recommendations
- Automated AI evaluations
- AI observability and cost tracking
- Authentication and authorization
- Production deployment and monitoring

## Project Objectives

The project aims to demonstrate practical engineering capabilities across four major domains:

### AI Engineering

- Large language model integration
- Prompt and context engineering
- Structured outputs and tool calling
- Agentic workflows
- Retrieval-augmented generation
- Model Context Protocol
- AI evaluations, security, and observability

### Backend Engineering

- REST API design
- Modular application architecture
- Database design and persistence
- Asynchronous background processing
- Reliable message-driven workflows
- Fault tolerance and scalability

### Frontend Engineering

- Responsive and accessible user interfaces
- Incident management dashboards
- Real-time investigation updates
- Interactive evidence visualization
- Application state management

### Cloud and DevOps Engineering

- Containerization
- Continuous integration and deployment
- Cloud infrastructure
- Production monitoring
- Security and secrets management
- Backup and failure recovery

## Proposed Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, TypeScript |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| Vector Search | pgvector |
| Message Broker | RabbitMQ |
| Background Processing | Celery |
| Caching (optional) | Redis or Valkey |
| AI Integration | Hosted LLM APIs |
| Agent Orchestration | LangGraph, if required |
| Protocol Integration | MCP |
| Infrastructure Monitoring | Prometheus, Grafana |
| Log Management | Loki |
| AI Observability | Langfuse |
| Containerization | Docker |
| Cloud Infrastructure | Google Cloud Platform |
| CI/CD | GitHub Actions |

The technology stack may evolve based on learning outcomes, architectural requirements, and measured performance.

## Engineering Principles

- Keep the architecture simple and modular.
- Introduce complexity only when justified.
- Prioritize correctness, reliability, security, and maintainability.
- Validate AI-generated conclusions against available evidence.
- Treat external and retrieved information as untrusted data.
- Prefer read-only operational integrations.
- Require human judgment before production remediation.
- Measure AI performance instead of relying on assumptions.
- Maintain clear documentation of architectural decisions.

## Development Approach

IncidentLens follows an incremental, learning-driven development methodology.

Each development milestone consists of:

1. Learning the required theoretical concepts.
2. Completing independent practical exercises.
3. Understanding and designing the required components.
4. Implementing the project feature.
5. Testing and evaluating the implementation.
6. Documenting decisions, outcomes, and progress.

The objective is to develop both a functional software product and a deep understanding of the engineering principles behind it.

## Project Documentation

| Document | Description |
|---|---|
| AGENTS.md | Instructions for AI coding agents |
| docs/requirements.md | Product requirements and scope |
| docs/architecture.md | System architecture and component responsibilities |
| docs/development.md | Local toolchain, setup, and day-to-day commands |
| docs/roadmap.md | Learning and development roadmap |
| docs/progress.md | Milestones and development progress |
| docs/decisions/ | Architecture decision records |

## Project Status

Early development and learning phase.

The features, architecture, and technology choices described in this document represent the proposed project design rather than completed functionality.

## Safety and Scope

IncidentLens is an investigation and decision-support platform. It does not autonomously modify production infrastructure.

Development and public demonstrations will use synthetic or explicitly authorized operational data.