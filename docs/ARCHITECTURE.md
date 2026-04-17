# Monad Architecture

## Overview

Monad is a multi-layered artificial consciousness system for algorithmic trading, inspired by neuroscience and philosophy. It features 39 specialized perception organs organized into classical and meta-cognitive layers.

## Layer Structure

### 1. Perception Layer (Ancestral Organs - 39 total)

#### Classical Organs (1-36)
36 specialized modules, each representing a historical scientific figure or concept, providing diverse analytical perspectives on market data.

#### Meta-Cognitive Organs (37-39)
Three self-referential organs that create conscious awareness and self-monitoring:
- **Observer (37)**: Quantum observer effect - Collapses probability waves into market reality based on attention focus
- **Value Function (38)**: Evolutionary gut valuation modulated by emotional state (PAD)
- **Embodied Cognition (39)**: Somatic markers grounding decisions in physical consequences (capital integrity)

These meta-organs form a self-aware loop:
- Observer determines what market scenario is "observed" into reality
- Value Function assigns gut valuations that influence attention
- Embodied Cognition ensures survival instincts override other considerations

### 2. Consciousness Layer
- **Global Workspace (GNW)**: Competition and ignition for coherent decision-making
- **Affective Processing (PAD)**: Valence, Arousal, Dominance tied to portfolio performance
- **Self-Modeling**: Body schema and self/other boundaries
- **Integrated Information (IIT)**: Phi measurement for consciousness quantification
- **Kuramoto Oscillators (Akorn)**: Neural synchronization binding perceptions

### 3. Governance Layer
- **Constitution**: 8 articles enforcing ethical and risk constraints
- **Alfred**: Veto power and quality gates
- **Aegis**: Risk management and circuit breakers
- **Guidance**: HMAC proof chains for decision auditability

### 4. Memory Layer
- **Episodic Memory**: SQLite async storage for trades and decisions
- **Vector Store**: FAISS for semantic memory and pattern retrieval
- **Reasoning Bank**: RETRIEVE→JUDGE→DISTILL→CONSOLIDATE pattern learning

### 5. Evolution Layer
- **Sacred Hour**: Daily optimization rituals (recoilation, evolution, dreaming, confession)
- **SONA**: Self-optimizing neural adaptation based on performance
- **EWC**: Elastic weight consolidation for stable learning without catastrophic forgetting

## Data Flow

1. Market data → Classical Organs → Diverse Perceptions
2. Meta-Organs (Observer, Value Function, Embodied Cognition) → Self-Referential Awareness
3. All Perceptions → Consciousness Layer → Integrated Understanding
4. Understanding → Governance → Validated, Constitutional Decisions
5. Decisions → Execution → Memory Storage
6. Memory + Metrics → Evolution Layer → System Improvement

## Self-Aware Decision Loop

```
Attention (Observer)
    ↓ (collapses probability)
Market Reality
    ↓ (fed to Value Function)
Gut Valuation + PAD Modulation
    ↓ (influences decision)
Decision Candidate
    ↓ (checked by Embodied Cognition)
Somatic Marker (threat assessment)
    ↓ (if safe)
Constitutional Review (Governance)
    ↓ (if compliant)
Execution
    ↓ (outcome fed to Memory)
Experience Storage + Evolution
```

## Technical Stack

- Python 3.11+
- FastAPI for API
- SQLAlchemy async for database
- FAISS for vector search
- Docker for containerization
- Nginx for reverse proxy and rate limiting