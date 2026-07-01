# ARIA - Technical Details (v1)

## Purpose

This document captures the technical architecture and implementation
decisions for ARIA v1.

## High-Level Architecture

ARIA follows an **Orchestrated Blackboard Architecture**.

The Blackboard is the **single authoritative source of truth** for every
active research project.

-   Agents are stateless.
-   The Orchestrator is stateless with respect to research state.
-   Humans collaborate through the Blackboard.
-   Every meaningful piece of research state exists only on the
    Blackboard.


                        Human
                          │
                          ▼
                        React Frontend
                          │
                        REST / WebSocket API
                          │
                          ▼
                        FastAPI Backend
                          │
            ┌─────────────┴─────────────┐
            ▼                           ▼
     Orchestrator ◄──── observe ───► Blackboard
            │                           ▲
            │                           │
            │                     Read / Write
            ▼                           │
        ┌────┼──────┬──────┬──────┬──────┘
        │    │      │      │      │
        Planner Retriever Critic Analyzer Debate
              │
              ▼
          Active Research State
              │
              ▼
          PostgreSQL (persistent)
          Redis (ephemeral/cache)

## Architectural Invariants

### Blackboard

-   Single authoritative representation of an investigation.
-   Shared by all agents, orchestrator, user all exclusively interact through the blackboard.
-   No component stores independent research state.

### Orchestrator

Responsibilities: - Observe the Blackboard. - Decide the next capability
to execute. - Trigger critique, retrieval, verification and debate. -
Request human review. - Never own research state.

### Agents

-   Stateless.
-   Replaceable.
-   Independent.
-   Communicate only through the Blackboard.

## Memory Model

### V1

Only the Blackboard exists as the active research state.

### Future

User personalization and long-term preferences will be introduced as a
separate subsystem.

## Technology Stack

### Backend

-   Python 3.13+
-   FastAPI
-   Pydantic v2
-   SQLAlchemy 2.x
-   Alembic
-   asyncio

### Frontend

-   React
-   Vite
-   Tailwind CSS
-   shadcn/ui

### Storage

-   PostgreSQL
-   Redis
-   Local filesystem for documents

### AI

-   Qwen Cloud
-   OpenAI-compatible API
-   Provider abstraction

### Development

-   Docker Compose
-   pytest
-   Ruff

## Core Principles

-   Blackboard is the single source of truth.
-   Evidence is separate from interpretation.
-   AI recommends; the user decides.
-   Humans remain in control.
-   Agents are replaceable capabilities.
-   Every conclusion must be traceable to evidence.

## Out of Scope (v1)

-   User personalization
-   Cross-project memory
-   Plugin SDK
-   Distributed execution
-   Multi-user collaboration
