"""
Interview Preparation AI
━━━━━━━━━━━━━━━━━━━━━━━━
Generates domain-specific interview questions (technical + HR).
Provides feedback on user answers with scoring.
"""
from typing import Dict, Any, List
import random


QUESTION_BANK = {
    "Machine Learning": {
        "technical": [
            {"q": "Explain the bias-variance tradeoff.", "d": "medium", "a": "Bias is error from simplistic assumptions; variance is error from sensitivity to training data. High bias = underfitting, high variance = overfitting. The tradeoff means reducing one often increases the other. Goal: find the sweet spot via cross-validation."},
            {"q": "What is the difference between L1 and L2 regularization?", "d": "medium", "a": "L1 (Lasso) adds absolute weight penalty, producing sparse models (feature selection). L2 (Ridge) adds squared weight penalty, shrinking weights toward zero without eliminating them. L1 is better for feature selection, L2 for preventing overfitting."},
            {"q": "How does a Random Forest work?", "d": "easy", "a": "Random Forest builds multiple decision trees on random subsets of data and features, then aggregates predictions (voting for classification, averaging for regression). This reduces overfitting and improves generalization."},
            {"q": "Explain gradient descent and its variants.", "d": "hard", "a": "Gradient descent minimizes a loss function by iteratively updating parameters in the direction of steepest descent. Variants: Batch GD (full dataset), SGD (single sample), Mini-batch GD (subset). Advanced: Adam, RMSprop, AdaGrad add momentum and adaptive learning rates."},
        ],
        "hr": [
            {"q": "Tell me about a challenging ML project you worked on.", "d": "easy", "a": "Use STAR: describe the Situation, Task, Action (data challenges, model selection), and Result (accuracy improvement, business impact)."},
            {"q": "How do you stay updated with the latest ML research?", "d": "easy", "a": "Mention arXiv, Papers with Code, ML podcasts, Kaggle competitions, attending conferences, and following key researchers on social media."},
        ],
    },
    "Software Development": {
        "technical": [
            {"q": "What are SOLID principles?", "d": "medium", "a": "S: Single Responsibility. O: Open/Closed. L: Liskov Substitution. I: Interface Segregation. D: Dependency Inversion. These principles promote maintainable, extensible OOP code."},
            {"q": "Explain the difference between SQL and NoSQL databases.", "d": "easy", "a": "SQL: structured, relational, ACID-compliant, schema-based (PostgreSQL, MySQL). NoSQL: flexible schema, horizontal scaling, various models (document, key-value, graph). Choose based on data structure and scalability needs."},
            {"q": "What is a REST API and its key principles?", "d": "easy", "a": "REST uses HTTP methods (GET, POST, PUT, DELETE) for CRUD. Key principles: stateless, uniform interface, resource-based URIs, use of HTTP status codes, support for JSON/XML."},
            {"q": "Explain microservices vs monolithic architecture.", "d": "hard", "a": "Monolithic: single codebase, easier to develop initially, harder to scale. Microservices: independent services, independently deployable, better scalability but added complexity (service discovery, communication, data consistency)."},
        ],
        "hr": [
            {"q": "Describe a time you had to debug a critical production issue.", "d": "medium", "a": "Use STAR method. Emphasize: systematic approach, logging/monitoring, root cause analysis, fix validation, and post-mortem documentation."},
        ],
    },
    "Data Science": {
        "technical": [
            {"q": "What is the Central Limit Theorem?", "d": "easy", "a": "CLT states that the distribution of sample means approaches a normal distribution as sample size increases, regardless of the population distribution. This enables hypothesis testing and confidence intervals."},
            {"q": "How do you handle missing data?", "d": "medium", "a": "Methods: removal (if < 5%), mean/median/mode imputation, KNN imputation, MICE, or using algorithms that handle missing values natively (XGBoost). Choice depends on missingness pattern (MCAR, MAR, MNAR)."},
            {"q": "Explain A/B testing.", "d": "medium", "a": "A/B testing compares two versions to determine which performs better. Steps: define hypothesis, determine sample size, randomly assign users, measure metrics, use statistical tests (t-test, chi-square) to determine significance."},
        ],
        "hr": [
            {"q": "How do you communicate complex findings to non-technical stakeholders?", "d": "easy", "a": "Use visualizations, analogies, focus on business impact, avoid jargon, tell a story with data, and provide actionable recommendations."},
        ],
    },
    "General": {
        "technical": [
            {"q": "What is Big O notation and why is it important?", "d": "easy", "a": "Big O describes algorithm time/space complexity. O(1) constant, O(n) linear, O(n²) quadratic, O(log n) logarithmic. Important for choosing efficient algorithms as data size grows."},
            {"q": "Explain the difference between a stack and a queue.", "d": "easy", "a": "Stack: LIFO (Last In, First Out) — push/pop. Queue: FIFO (First In, First Out) — enqueue/dequeue. Stacks for undo, recursion; queues for task scheduling, BFS."},
        ],
        "hr": [
            {"q": "Tell me about yourself.", "d": "easy", "a": "Structure: Present (current role/studies), Past (relevant experience), Future (career goals). Keep it 2 minutes, relevant to the role."},
            {"q": "Where do you see yourself in 5 years?", "d": "easy", "a": "Show ambition aligned with the company. Focus on skill growth, taking on responsibilities, and contributing to team success."},
            {"q": "Why should we hire you?", "d": "medium", "a": "Match your skills to their requirements, mention unique value you bring, show enthusiasm for the role, and reference specific achievements."},
        ],
    },
}


def get_interview_questions(domain: str = "General", count: int = 5) -> Dict[str, Any]:
    domain_key = None
    for key in QUESTION_BANK:
        if domain.lower() in key.lower() or key.lower() in domain.lower():
            domain_key = key
            break
    if not domain_key:
        domain_key = "General"

    questions = []
    qid = 1
    bank = QUESTION_BANK[domain_key]
    general = QUESTION_BANK.get("General", {"technical": [], "hr": []})

    tech_qs = bank.get("technical", []) + general.get("technical", [])
    hr_qs = bank.get("hr", []) + general.get("hr", [])
    all_qs = [(q, "technical") for q in tech_qs] + [(q, "hr") for q in hr_qs]
    random.shuffle(all_qs)

    for q_data, cat in all_qs[:count]:
        questions.append({
            "id": qid,
            "question": q_data["q"],
            "category": cat,
            "difficulty": q_data["d"],
            "domain": domain_key,
        })
        qid += 1

    return {"questions": questions, "domain": domain_key}


def evaluate_answer(question: str, answer: str, question_id: int = 0) -> Dict[str, Any]:
    answer_len = len(answer.strip())
    if answer_len < 20:
        score = 20
        feedback = "Your answer is too brief. Try to provide more detail and examples."
        strengths = ["You attempted the question"]
        improvements = ["Add specific examples", "Explain concepts in more depth", "Use the STAR method for behavioral questions"]
    elif answer_len < 100:
        score = 50
        feedback = "Good start, but you could expand your answer with more details and real examples."
        strengths = ["You addressed the question", "Reasonable length"]
        improvements = ["Add specific technical details", "Include real project examples", "Mention metrics or outcomes"]
    elif answer_len < 300:
        score = 72
        feedback = "Good answer with decent depth. Consider adding more specific examples or metrics."
        strengths = ["Detailed response", "Shows understanding", "Good structure"]
        improvements = ["Add quantitative metrics", "Connect to real experience", "Consider edge cases"]
    else:
        score = 88
        feedback = "Excellent, comprehensive answer! You demonstrate strong knowledge."
        strengths = ["Thorough and detailed", "Well-structured", "Shows deep understanding"]
        improvements = ["Practice being concise for time-limited interviews", "Prioritize key points"]

    # Find sample answer from bank
    sample = "A strong answer would include specific technical details, real-world examples, and demonstrate clear understanding of the underlying concepts."
    for domain_qs in QUESTION_BANK.values():
        for cat_qs in domain_qs.values():
            for q in cat_qs:
                if q["q"] == question:
                    sample = q["a"]
                    break

    return {
        "score": score,
        "feedback": feedback,
        "strengths": strengths,
        "improvements": improvements,
        "sample_answer": sample,
    }
