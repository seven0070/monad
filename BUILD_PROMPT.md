# Build Prompt for Monad System

This document outlines all files to be generated for the complete Monad system.

## Core Files
- README.md
- SOUL.md
- CONSTITUTION.md
- BUILD_PROMPT.md

## FastAPI Core (monad_core/)
- main.py: FastAPI app with lifespan, CORS, API key middleware
- api/endpoints.py: /perceive, /decide, /learn, /introspect/{id}, /health
- api/auth.py: X-MONAD-KEY header validation
- api/models.py: Pydantic models for requests/responses

## Ancestral Organs (monad_core/ancestors/)
- base.py: BaseOrgan abstract class
- registry.py: AncestorRegistry
- organs/: 36 organ files (newton.py, fourier.py, etc.)

## Consciousness Layer (monad_core/consciousness/)
- gnw.py: Global Workspace simulation
- akorn.py: Kuramoto oscillator binding
- pad.py: PAD homeostasis
- self_model.py: Body schema and self/other boundary
- iit.py: Phi measurement

## Governance Layer (monad_core/governance/)
- constitution.py: Enforces 8 articles
- alfred.py: Veto power and quality gate
- aegis.py: Risk limits and circuit breakers
- guidance.py: HMAC proof chain

## Memory Layer (monad_core/memory/)
- episodic.py: SQLite async storage
- vector_store.py: FAISS wrapper
- reasoning_bank.py: RETRIEVE→JUDGE→DISTILL→CONSOLIDATE

## Evolution Layer (monad_core/evolution/)
- sacred_hour.py: Daily evolution script
- sona.py: Self-optimizing pattern learning
- ewc.py: Elastic weight consolidation

## Utilities (monad_core/utils/)
- logging.py: Structured logging with loguru
- telegram.py: Alert notifications

## Docker & Deployment
- Dockerfile.monad
- Dockerfile.ollama
- Dockerfile.nginx
- nginx/nginx.conf
- requirements.txt
- .env.example
- docker-compose.yml
- scripts/setup.sh

## Documentation (docs/)
- ARCHITECTURE.md
- ANCESTORS.md
- DEPLOYMENT.md
- REAL_WORLD_CONNECTION.md

## Tests (tests/)
- test_api.py
- test_ancestors.py
- test_governance.py