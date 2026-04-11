"""
Hybrid Recommendation Engine — v2 (Advanced)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. Content-Based Filtering  — TF-IDF embeddings (cosine similarity)
2. Collaborative Filtering  — Item similarity based on shared applicants
3. Behavioral Learning      — Thompson Sampling on user interaction history
4. Explainable AI           — Feature attribution for each recommendation
5. Success Probability      — Multi-factor success scoring

Weighted blend: 55% content + 20% collaborative + 15% behavioral + 10% profile bonuses
"""
from typing import List, Dict, Any
import numpy as np

from ai.embeddings import compute_tfidf_scores
from ai.behavioral import thompson_sampling_scores
from ai.explainer import generate_explanation
from ai.career_predictor import compute_success_probability


# ── Helpers ───────────────────────────────────────────────────────────────────

def _cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return float(np.dot(a, b) / (norm_a * norm_b))


# ── Content-Based Filtering (TF-IDF) ─────────────────────────────────────────

def content_based_scores(profile, internships) -> Dict[int, float]:
    """Score each internship using TF-IDF embeddings."""
    if not profile:
        return {i.id: 0.0 for i in internships}

    # Combine all student skill sources
    student_skills_parts = []
    for field in [profile.skills, profile.resume_skills, profile.interests]:
        if field:
            student_skills_parts.append(field)

    student_skills_str = ",".join(student_skills_parts)

    # Get TF-IDF scores
    tfidf_scores = compute_tfidf_scores(student_skills_str, internships)

    # Add profile bonuses
    preferred_domain = (profile.preferred_domain or "").lower()
    preferred_location = (profile.preferred_location or "").lower()
    cgpa = profile.cgpa or 0.0

    scores = {}
    for i in internships:
        base = tfidf_scores.get(i.id, 0.0)

        # Domain match bonus (+0.15)
        domain_bonus = 0.15 if preferred_domain and preferred_domain in (i.domain or "").lower() else 0.0
        # Location match bonus (+0.10)
        loc_bonus = 0.10 if preferred_location and (
            preferred_location in (i.location or "").lower() or i.is_remote
        ) else 0.0
        # CGPA bonus: scaled 0–0.05
        cgpa_bonus = 0.05 * min(1.0, max(0.0, (cgpa - 5.0) / 5.0))

        scores[i.id] = min(1.0, base + domain_bonus + loc_bonus + cgpa_bonus)

    return scores


# ── Collaborative Filtering ───────────────────────────────────────────────────

def collaborative_scores(internships, user_id: int, db) -> Dict[int, float]:
    """Item-based collaborative filtering using shared applicants."""
    import models

    my_apps = db.query(models.Application).filter(
        models.Application.student_id == user_id
    ).all()
    my_internship_ids = {a.internship_id for a in my_apps}

    if not my_internship_ids:
        return {i.id: 0.0 for i in internships}

    similar_user_apps = db.query(models.Application).filter(
        models.Application.internship_id.in_(my_internship_ids),
        models.Application.student_id != user_id
    ).all()

    similar_users = {a.student_id for a in similar_user_apps}
    if not similar_users:
        return {i.id: 0.0 for i in internships}

    all_similar_apps = db.query(models.Application).filter(
        models.Application.student_id.in_(similar_users)
    ).all()

    internship_popularity: Dict[int, int] = {}
    for a in all_similar_apps:
        if a.internship_id not in my_internship_ids:
            internship_popularity[a.internship_id] = internship_popularity.get(a.internship_id, 0) + 1

    max_count = max(internship_popularity.values()) if internship_popularity else 1

    scores = {}
    for i in internships:
        count = internship_popularity.get(i.id, 0)
        scores[i.id] = count / max_count if max_count > 0 else 0.0

    return scores


# ── Advanced Hybrid Recommender ───────────────────────────────────────────────

def get_recommendations(profile, internships, user_id: int, db) -> List[Dict[str, Any]]:
    """
    Returns a ranked list of internships with hybrid scores,
    explanations, and success probability.

    Each item:
    {
        "internship": <ORM obj>,
        "score": float,
        "explanation": { reasons: [...], feature_contributions: {...}, ... },
        "success_probability": int
    }
    """
    if not internships:
        return []

    # Compute all component scores
    cb_scores = content_based_scores(profile, internships)
    cf_scores = collaborative_scores(internships, user_id, db)
    bh_scores = thompson_sampling_scores(internships, user_id, db)

    # New advanced weighting
    WEIGHT_CB = 0.55
    WEIGHT_CF = 0.20
    WEIGHT_BH = 0.15
    WEIGHT_BONUS = 0.10

    results = []
    for i in internships:
        cb = cb_scores.get(i.id, 0.0)
        cf = cf_scores.get(i.id, 0.0)
        bh = bh_scores.get(i.id, 0.0)

        # Profile bonus (already embedded in content score, but add a small independent signal)
        bonus = 0.0
        if profile:
            pref_domain = (profile.preferred_domain or "").lower()
            if pref_domain and pref_domain in (i.domain or "").lower():
                bonus += 0.5
            if i.is_remote:
                bonus += 0.2
            bonus = min(1.0, bonus)

        hybrid_score = WEIGHT_CB * cb + WEIGHT_CF * cf + WEIGHT_BH * bh + WEIGHT_BONUS * bonus

        # Generate explanation
        explanation = generate_explanation(
            profile, i,
            content_score=cb,
            collab_score=cf,
            behavioral_score=bh,
            hybrid_score=hybrid_score,
        )

        # Success probability
        success_prob = compute_success_probability(profile, i, content_score=cb)

        results.append({
            "internship": i,
            "score": hybrid_score,
            "explanation": explanation,
            "success_probability": success_prob,
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results
