"""
Embeddings Module — TF-IDF based skill embedding system.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Replaces raw binary vectors with TF-IDF weighted embeddings
for more accurate skill-to-internship matching.
"""
from typing import List, Dict, Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def _skills_to_document(skill_str: str) -> str:
    """Convert comma-separated skills into a space-separated 'document'."""
    if not skill_str:
        return ""
    return " ".join(s.strip().lower() for s in skill_str.split(",") if s.strip())


def build_tfidf_embeddings(
    student_skills: str,
    internship_docs: List[str],
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Build TF-IDF vectors for the student and all internships.
    Returns (student_vector, internship_matrix).
    """
    student_doc = _skills_to_document(student_skills)
    intern_docs = [_skills_to_document(d) for d in internship_docs]

    all_docs = [student_doc] + intern_docs

    # Handle edge case: no skills at all
    non_empty = [d for d in all_docs if d.strip()]
    if len(non_empty) < 2:
        n = len(intern_docs)
        return np.zeros((1, 1)), np.zeros((n, 1))

    vectorizer = TfidfVectorizer(
        token_pattern=r"(?u)\b[\w\+\#\.]+\b",  # supports c++, c#, node.js
        lowercase=True,
        norm="l2",
    )
    tfidf_matrix = vectorizer.fit_transform(all_docs)

    student_vec = tfidf_matrix[0:1]       # 1×features
    intern_mat = tfidf_matrix[1:]         # N×features

    return student_vec, intern_mat


def compute_tfidf_scores(
    student_skills: str,
    internships,
) -> Dict[int, float]:
    """
    Compute TF-IDF cosine similarity between a student's skills
    and each internship's requirements.

    Returns {internship_id: similarity_score}
    """
    if not internships:
        return {}

    intern_docs = [i.requirements or "" for i in internships]
    student_vec, intern_mat = build_tfidf_embeddings(student_skills, intern_docs)

    if student_vec.shape[1] <= 1 and np.all(student_vec == 0):
        return {i.id: 0.0 for i in internships}

    similarities = cosine_similarity(student_vec, intern_mat).flatten()

    scores = {}
    for idx, internship in enumerate(internships):
        scores[internship.id] = float(similarities[idx])

    return scores
