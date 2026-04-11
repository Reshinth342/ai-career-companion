"""
Behavioral Learning System — Multi-Armed Bandit (Thompson Sampling)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Tracks user click-through and application patterns per domain.
Uses Thompson Sampling to balance exploration vs exploitation,
boosting internships in domains the user interacts with most.
"""
from typing import Dict, List
from collections import defaultdict
import numpy as np
from sqlalchemy.orm import Session
import models


def _get_interaction_counts(db: Session, user_id: int) -> Dict[str, Dict[str, int]]:
    """
    Get per-domain interaction counts.
    Returns { domain: { "clicks": N, "views": N, "applies": N } }
    """
    interactions = db.query(models.InteractionLog).filter(
        models.InteractionLog.user_id == user_id
    ).all()

    counts: Dict[str, Dict[str, int]] = defaultdict(lambda: {"clicks": 0, "views": 0, "applies": 0})
    for log in interactions:
        domain = (log.domain or "general").lower().strip()
        event = log.event or "view"
        if event == "click":
            counts[domain]["clicks"] += 1
        elif event == "apply":
            counts[domain]["applies"] += 1
        else:
            counts[domain]["views"] += 1

    return dict(counts)


def thompson_sampling_scores(
    internships,
    user_id: int,
    db: Session,
) -> Dict[int, float]:
    """
    Use Thompson Sampling (Beta distribution) to score internships
    based on user interaction history per domain.

    Alpha = successes (clicks + 2×applies)
    Beta  = total views - successes + 1

    Returns {internship_id: score}
    """
    counts = _get_interaction_counts(db, user_id)

    if not counts:
        # No interactions yet → uniform prior (exploration)
        return {i.id: 0.0 for i in internships}

    scores = {}
    for internship in internships:
        domain = (internship.domain or "general").lower().strip()
        domain_data = counts.get(domain, {"clicks": 0, "views": 0, "applies": 0})

        successes = domain_data["clicks"] + 2 * domain_data["applies"]
        total = domain_data["views"] + domain_data["clicks"] + domain_data["applies"]
        failures = max(1, total - successes)

        alpha = max(1, successes + 1)
        beta = max(1, failures + 1)

        # Thompson sampling: draw from Beta(alpha, beta)
        sample = np.random.beta(alpha, beta)
        scores[internship.id] = float(sample)

    # Normalize to 0–1
    max_score = max(scores.values()) if scores else 1.0
    if max_score > 0:
        scores = {k: v / max_score for k, v in scores.items()}

    return scores


def get_behavioral_signals(user_id: int, db: Session) -> Dict[str, float]:
    """Get a summary of behavioral signals for a user (for analytics)."""
    counts = _get_interaction_counts(db, user_id)
    signals = {}
    for domain, data in counts.items():
        engagement = data["clicks"] + 3 * data["applies"]
        signals[domain] = float(engagement)
    return signals
