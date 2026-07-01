# ARIA --- Vision & High-Level Architecture (v1)

## Status

**Document Version:** v1.0 (Pre-Implementation)

This document captures the current product vision, architectural
direction, and design philosophy for ARIA before implementation begins.

------------------------------------------------------------------------

# What is ARIA?

ARIA is a collaborative, agentic research operating system designed to
assist users in conducting deep, transparent, and evidence-based
research.

Rather than acting as an answer generator, ARIA acts as a research
partner that helps users transform open-ended objectives into structured
investigations, collect and validate evidence, expose conflicting
viewpoints, and optionally assist in analysis and conclusion generation.

The user remains the owner of the research process.

------------------------------------------------------------------------

# Problem Statement

Current AI research assistants typically:

-   Produce answers instead of investigations.
-   Blend evidence with interpretation.
-   Hide intermediate reasoning.
-   Lose context across sessions.
-   Provide little transparency into why conclusions were reached.
-   Make it difficult for humans to intervene during the research
    process.

ARIA aims to solve these shortcomings by making research iterative,
inspectable, collaborative, and persistent.

------------------------------------------------------------------------

# Vision

ARIA should become a long-lived research workspace where investigations
can evolve over multiple sessions while remaining transparent,
traceable, and collaborative.

It should function as a research operating system rather than a chatbot.

------------------------------------------------------------------------

# Core Philosophy

## Separation of Evidence and Interpretation

Evidence collection and interpretation are different activities.

Evidence should exist independently from conclusions.

Interpretation is an optional layer built upon verified evidence.

## Human in the Loop

The user is always the principal investigator.

ARIA proposes.

The user decides.

Human intervention is possible throughout the research lifecycle.

## Transparency

Every artifact should expose:

-   provenance
-   version history
-   supporting evidence
-   conflicting evidence
-   confidence
-   review status

## Research Over Answers

ARIA performs investigations.

Reports are outputs of investigations---not the primary product.

The primary product is an evolving research workspace.

------------------------------------------------------------------------

# Research Lifecycle

1.  Define research objective.
2.  Optionally refine the objective through AI suggestions.
3.  Plan the investigation.
4.  Gather evidence.
5.  Verify evidence.
6.  Organize knowledge.
7.  Detect contradictions and gaps.
8.  Optionally perform analysis.
9.  Optionally generate conclusions.
10. Produce transparent reports.

The process is iterative rather than strictly linear.

------------------------------------------------------------------------

# Research Modes

## Evidence Mode

Responsible for:

-   planning
-   retrieval
-   verification
-   evidence organization
-   contradiction discovery
-   source evaluation

This mode does **not** produce authoritative conclusions.

## Analysis Mode (Optional)

Built on top of Evidence Mode.

Responsible for:

-   interpretation
-   comparison
-   reasoning
-   trade-off analysis
-   recommendations
-   conclusions

Every interpretation must remain traceable to supporting evidence.


# Guiding Principle

> The user owns the research. ARIA owns the recommendations.

This principle governs every interaction within the system.
