"""
Episodic memory - SQLite async storage for trades/decisions.
"""

import aiosqlite
import json
from typing import List, Dict, Any
from datetime import datetime
from monad_core.api.models import TradeDecision


class EpisodicMemory:
    """Async SQLite storage for episodic memories."""

    DB_PATH = "monad_memory.db"

    @staticmethod
    async def init_db():
        """Initialize database tables."""
        async with aiosqlite.connect(EpisodicMemory.DB_PATH) as db:
            await db.execute("""
                CREATE TABLE IF NOT EXISTS episodes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    decision TEXT NOT NULL,
                    outcome TEXT NOT NULL,
                    feedback TEXT
                )
            """)
            await db.commit()

    @staticmethod
    async def store_experience(decision: TradeDecision, outcome: Dict[str, Any], feedback: str = None):
        """Store a trading experience."""
        async with aiosqlite.connect(EpisodicMemory.DB_PATH) as db:
            await db.execute("""
                INSERT INTO episodes (timestamp, decision, outcome, feedback)
                VALUES (?, ?, ?, ?)
            """, (
                datetime.utcnow().isoformat(),
                json.dumps(decision.dict()),
                json.dumps(outcome),
                feedback
            ))
            await db.commit()

    @staticmethod
    async def get_recent_decisions(limit: int = 10) -> List[TradeDecision]:
        """Get recent trading decisions."""
        async with aiosqlite.connect(EpisodicMemory.DB_PATH) as db:
            cursor = await db.execute("""
                SELECT decision FROM episodes
                ORDER BY timestamp DESC
                LIMIT ?
            """, (limit,))

            rows = await cursor.fetchall()
            decisions = []

            for row in rows:
                decision_data = json.loads(row[0])
                decisions.append(TradeDecision(**decision_data))

            return decisions

    @staticmethod
    async def get_similar_experiences(context: Dict[str, Any], limit: int = 5) -> List[Dict[str, Any]]:
        """Retrieve similar past experiences."""
        # Simplified similarity - in practice would use vector similarity
        async with aiosqlite.connect(EpisodicMemory.DB_PATH) as db:
            cursor = await db.execute("""
                SELECT decision, outcome FROM episodes
                ORDER BY timestamp DESC
                LIMIT ?
            """, (limit * 2,))

            rows = await cursor.fetchall()
            experiences = []

            for row in rows:
                decision = json.loads(row[0])
                outcome = json.loads(row[1])
                experiences.append({
                    "decision": decision,
                    "outcome": outcome,
                    "similarity": 0.8  # Simplified
                })

            return experiences[:limit]