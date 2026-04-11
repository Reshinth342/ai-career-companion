from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime


# ── Auth ─────────────────────────────────────────────────────────────────────
class RegisterRequest(BaseModel):
    email: str
    password: str
    role: str = "student"          # student | admin


class LoginRequest(BaseModel):
    email: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: str
    user_id: int


# ── Student Profile ───────────────────────────────────────────────────────────
class ProfileUpdate(BaseModel):
    full_name: Optional[str] = None
    university: Optional[str] = None
    degree: Optional[str] = None
    cgpa: Optional[float] = None
    skills: Optional[str] = None
    interests: Optional[str] = None
    preferred_domain: Optional[str] = None
    preferred_location: Optional[str] = None
    bio: Optional[str] = None


class ProfileResponse(BaseModel):
    id: int
    user_id: int
    full_name: str
    university: str
    degree: str
    cgpa: float
    skills: str
    interests: str
    preferred_domain: str
    preferred_location: str
    resume_path: str
    resume_skills: str
    bio: str

    class Config:
        from_attributes = True


# ── Company ───────────────────────────────────────────────────────────────────
class CompanyResponse(BaseModel):
    id: int
    name: str
    industry: str
    website: str
    logo_url: str
    description: str

    class Config:
        from_attributes = True


# ── Internship ────────────────────────────────────────────────────────────────
class InternshipCreate(BaseModel):
    company_id: int
    title: str
    domain: str
    description: str
    requirements: str
    location: str
    stipend: int = 0
    duration: str
    is_remote: bool = False
    deadline: str = ""


class InternshipResponse(BaseModel):
    id: int
    company_id: int
    title: str
    domain: str
    description: str
    requirements: str
    location: str
    stipend: int
    duration: str
    is_remote: bool
    is_stipend: bool
    apply_url: str
    source: str
    is_approved: bool
    deadline: str
    company: Optional[CompanyResponse] = None

    class Config:
        from_attributes = True


# ── Explanation (XAI) ─────────────────────────────────────────────────────────
class ExplanationResponse(BaseModel):
    reasons: List[str]
    feature_contributions: Dict[str, float]
    skill_overlap: Dict[str, Any]
    summary: str


class InternshipWithScore(BaseModel):
    internship: InternshipResponse
    score: float
    match_percent: int
    explanation: Optional[ExplanationResponse] = None
    success_probability: Optional[int] = None


class MatchScoreRequest(BaseModel):
    internship_ids: Optional[List[int]] = None
    limit: int = 50


class MatchComponentScores(BaseModel):
    skill_match: int
    resume_quality: int
    interest_match: int
    location_match: int


class ResumeStatusSummary(BaseModel):
    score: int
    factors: Dict[str, float]


class InternshipMatchResult(BaseModel):
    internship: InternshipResponse
    match_score: int
    apply_readiness: int
    matched_skills: List[str]
    missing_skills: List[str]
    why_this_internship: List[str]
    skill_gap_suggestions: List[str]
    component_scores: MatchComponentScores
    resume_status: ResumeStatusSummary


class MatchScoreResponse(BaseModel):
    total: int
    results: List[InternshipMatchResult]


# ── Application ───────────────────────────────────────────────────────────────
class ApplicationCreate(BaseModel):
    internship_id: int
    cover_letter: str = ""


class ApplicationResponse(BaseModel):
    id: int
    student_id: int
    internship_id: int
    status: str
    cover_letter: str
    applied_at: datetime
    internship: Optional[InternshipResponse] = None

    class Config:
        from_attributes = True


# ── Admin Analytics ───────────────────────────────────────────────────────────
class AnalyticsResponse(BaseModel):
    total_students: int
    total_internships: int
    total_applications: int
    total_companies: int
    applications_by_status: dict
    top_domains: List[dict]


# ── Interaction / Behavioral Tracking ─────────────────────────────────────────
class InteractionCreate(BaseModel):
    event: str = "click"              # click | view | time_spent | apply
    internship_id: Optional[int] = None
    value: Optional[float] = 1.0
    domain: Optional[str] = ""


# ── Skill Gap Analysis ───────────────────────────────────────────────────────
class SkillGapResource(BaseModel):
    name: str
    url: str
    platform: str


class SkillGapItem(BaseModel):
    skill: str
    demand_count: int
    resource: Optional[SkillGapResource] = None


class SkillGapResponse(BaseModel):
    student_skills: List[str]
    gap_skills: List[SkillGapItem]
    readiness_by_domain: Dict[str, int]
    overall_readiness: int
    top_demand_skills: List[Dict[str, Any]]


# ── Career Path Prediction ───────────────────────────────────────────────────
class CareerPathItem(BaseModel):
    career: str
    confidence: int
    icon: str
    description: str
    matching_skills: List[str]
    skills_to_learn: List[str]


class CareerPathResponse(BaseModel):
    careers: List[CareerPathItem]


# ── Chatbot ──────────────────────────────────────────────────────────────────
class ChatRequest(BaseModel):
    message: str


class ChatMessageOut(BaseModel):
    role: str
    content: str
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ChatResponse(BaseModel):
    reply: str
    suggestions: List[str] = []


class ChatHistoryResponse(BaseModel):
    messages: List[ChatMessageOut]


# ── Resume Builder ───────────────────────────────────────────────────────────
class ResumeGenerateRequest(BaseModel):
    experience: str = ""
    projects: str = ""
    certifications: str = ""


class ATSScoreResponse(BaseModel):
    score: int
    grade: str
    breakdown: Dict[str, Any]
    suggestions: List[str]


class ResumeEnhanceResponse(BaseModel):
    enhanced_summary: str
    keyword_suggestions: List[str]
    impact_tips: List[str]
    overall_tips: List[str]


# ── Course Recommendations ───────────────────────────────────────────────────
class CourseItem(BaseModel):
    title: str
    url: str
    platform: str
    platform_logo: str = ""   # URL or CSS class for logo
    difficulty: str           # beginner | intermediate | advanced
    duration: str
    rating: float
    match_score: int          # 0-100
    skills_covered: List[str]
    reason: str


class CourseRecommendationResponse(BaseModel):
    courses: List[CourseItem]
    based_on: List[str]       # skills/gaps used for recommendation


# ── User Courses & Verification ──
class UserCourseOut(BaseModel):
    id: int
    user_id: int
    course_title: str
    platform: str
    status: str
    certificate_path: str
    completed_at: Optional[datetime] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class CourseVerifyRequest(BaseModel):
    course_title: str
    platform: str


# ── Career Roadmap ───────────────────────────────────────────────────────────
class RoadmapStep(BaseModel):
    phase: str                # Learn | Practice | Build | Apply
    title: str
    description: str
    duration: str
    resources: List[str]
    skills: List[str]


class RoadmapRequest(BaseModel):
    goal: str                 # e.g. "Machine Learning" or "Agriculture"


class RoadmapResponse(BaseModel):
    domain: str
    total_duration: str
    steps: List[RoadmapStep]


# ── Project Ideas ────────────────────────────────────────────────────────────
class ProjectIdea(BaseModel):
    title: str
    description: str
    difficulty: str           # beginner | intermediate | advanced
    tech_stack: List[str]
    learning_outcomes: List[str]
    estimated_time: str


class ProjectResponse(BaseModel):
    projects: List[ProjectIdea]


# ── Interview Prep ───────────────────────────────────────────────────────────
class InterviewQuestion(BaseModel):
    id: int
    question: str
    category: str             # technical | hr | situational
    difficulty: str           # easy | medium | hard
    domain: str


class InterviewQuestionsResponse(BaseModel):
    questions: List[InterviewQuestion]
    domain: str


class InterviewAnswerRequest(BaseModel):
    question_id: int
    question: str
    answer: str


class InterviewFeedbackResponse(BaseModel):
    score: int                # 0-100
    feedback: str
    strengths: List[str]
    improvements: List[str]
    sample_answer: str


# ── Notifications ────────────────────────────────────────────────────────────
class NotificationOut(BaseModel):
    id: int
    type: str
    title: str
    message: str
    is_read: bool
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class NotificationsResponse(BaseModel):
    notifications: List[NotificationOut]
    unread_count: int


# ── Career Twin ──────────────────────────────────────────────────────────────
class CareerSimulation(BaseModel):
    domain: str
    success_probability: int
    personal_match: int
    time_to_job: str
    entry_salary_range: str
    demand_trend: str
    difficulty: str
    key_skills_needed: List[str]
    market_saturation: str
    remote_friendly: bool


class CareerTwinResponse(BaseModel):
    simulations: List[CareerSimulation]
    recommended_path: str
    fastest_path: str
    insight: str


# ── Navigator ────────────────────────────────────────────────────────────────
class NBAAction(BaseModel):
    action: str
    type: str
    impact: str
    icon: str


class NavigatorResponse(BaseModel):
    target_domain: str
    readiness: int
    core_skills_matched: List[str]
    core_skills_missing: List[str]
    next_best_action: NBAAction
    all_domains_readiness: List[Dict[str, Any]]


# ── Gamification ─────────────────────────────────────────────────────────────
class GamificationResponse(BaseModel):
    xp: int
    level: int
    badges: List[str]
    next_level_xp: int
    progress_pct: int


# ── Predictive Intelligence ──────────────────────────────────────────────────
class SkillTrendItem(BaseModel):
    skill: str
    demand: int
    trend: str
    growth_6m: int
    category: str
    user_has: bool


class PredictiveTrendsResponse(BaseModel):
    all_trends: List[SkillTrendItem]
    rising_stars: List[SkillTrendItem]
    total_tracked: int


class PredictiveSuccessResponse(BaseModel):
    success_score: int
    grade: str
    prediction: str
    factors: Dict[str, Any]


# ── GitHub Analyzer ──────────────────────────────────────────────────────────
class GitHubLanguage(BaseModel):
    language: str
    repo_count: int


class GitHubAnalysisResponse(BaseModel):
    username: str
    name: str
    avatar_url: str
    bio: Optional[str] = ""
    public_repos: int
    followers: int
    languages: List[GitHubLanguage]
    extracted_skills: List[str]
    total_stars: int
    total_forks: int
    activity_level: str
    skill_summary: str


# ── Timeline ─────────────────────────────────────────────────────────────────
class TimelineMilestone(BaseModel):
    title: str
    readiness_projected: int
    achievements: List[str]
    focus_area: str


class TimelineResponse(BaseModel):
    domain: str
    current_readiness: int
    milestones: List[TimelineMilestone]
    career_velocity: str


# ── Advanced Resume AI (claude3 v2) ──────────────────────────────────────────

class DomainTemplateResponse(BaseModel):
    domain: str
    sections: List[str]
    section_labels: Dict[str, str]
    tips: List[str]
    keywords: List[str]
    color: str
    available_domains: List[str]


class ResumeVersionItem(BaseModel):
    version: str
    label: str
    icon: str
    focus: str
    tips: List[str]
    generated_summary: str
    sections_priority: List[str]


class ResumeVersionsResponse(BaseModel):
    versions: List[ResumeVersionItem]


class BulletPointItem(BaseModel):
    original: str
    enhanced: str
    metric_suggestion: str
    action_verb_used: str


class BulletPointsRequest(BaseModel):
    texts: List[str]
    domain: str = ""


class BulletPointsResponse(BaseModel):
    bullets: List[BulletPointItem]
    total: int


class RecruiterSimResponse(BaseModel):
    selection_probability: int
    verdict: str
    estimated_scan_time: str
    factors: Dict[str, Any]
    strengths: List[str]
    improvements: List[str]
    recruiter_notes: str


class PersonalizeRequest(BaseModel):
    company: str
    role: str = ""


class PersonalizeResponse(BaseModel):
    company: str
    company_culture: str
    company_values: List[str]
    tailored_summary: str
    matching_keywords: List[str]
    missing_keywords: List[str]
    personalization_tip: str
    role: str
    match_score: int


class MultiLangSection(BaseModel):
    heading: str
    content: Any
    type: str


class MultiLangResumeResponse(BaseModel):
    language: str
    language_label: str
    name: str
    email: str
    sections: List[MultiLangSection]
    supported_languages: List[str]


# ── Role-Based Resume Customization ──────────────────────────────────────────
class RoleCustomizeRequest(BaseModel):
    target_role: str        # e.g. "Frontend Developer"


class RoleCustomizeResponse(BaseModel):
    target_role: str
    tailored_keywords: List[str]
    sections_order: List[str]
    matching_skills: List[str]
    skills_to_add: List[str]
    tailored_summary: str
    match_percentage: int
    tips: List[str]
    available_roles: List[str]


# ── Resume Upload Analyzer ───────────────────────────────────────────────────
class ResumeAnalysisFinding(BaseModel):
    issue: str
    suggestion: str
    severity: str

class ResumeAnalysisResponse(BaseModel):
    content_score: int
    grade: str
    word_count: int
    line_count: int
    sections_found: List[str]
    action_verbs_found: List[str]
    strengths: List[str]
    findings: List[ResumeAnalysisFinding]
    overall_summary: str


# ── LaTeX Resume Studio ──────────────────────────────────────────────────────
class LaTeXTemplateInfo(BaseModel):
    key: str
    label: str
    description: str
    icon: str

class LaTeXResumeRequest(BaseModel):
    template: str = "minimal"       # minimal | modern | academic | industry
    target_role: str = ""           # optional role for customization
    full_name: str = ""
    email: str = ""
    university: str = ""
    degree: str = ""
    cgpa: float = 0.0
    skills: str = ""
    interests: str = ""
    preferred_domain: str = ""
    bio: str = ""
    experience: str = ""
    projects: str = ""
    certifications: str = ""

class LaTeXResumeResponse(BaseModel):
    latex_code: str
    template: str
    template_label: str
    available_templates: List[LaTeXTemplateInfo]

class LaTeXTemplatesResponse(BaseModel):
    templates: List[LaTeXTemplateInfo]


class LaTeXCompileRequest(BaseModel):
    latex_code: str


class LaTeXCompileIssue(BaseModel):
    line: Optional[int] = None
    message: str
    context: str = ""


class LaTeXCompileResponse(BaseModel):
    success: bool
    pdf_base64: Optional[str] = None
    errors: List[LaTeXCompileIssue]
    warnings: List[str]
    engine: str


class LaTeXImproveSectionRequest(BaseModel):
    section_name: str = "experience"
    content: str
    target_role: str = ""


class LaTeXImproveSectionResponse(BaseModel):
    improved_text: str
    latex_snippet: str
    tips: List[str]


class LaTeXSectionGenerateRequest(BaseModel):
    section_type: str
    title: str = ""


class LaTeXSectionGenerateResponse(BaseModel):
    section_type: str
    latex_snippet: str


# ── AI Career Mentor (claude3) ───────────────────────────────────────────────

class MentorRequest(BaseModel):
    message: str
    category: Optional[str] = None   # career | resume | skill | course | internship | roadmap | motivation


class MentorStep(BaseModel):
    step_number: int
    action: str
    detail: str


class MentorResponse(BaseModel):
    insight: str
    steps: List[MentorStep]
    bonus_tip: str
    category: str
    suggestions: List[str] = []


class MentorHistoryResponse(BaseModel):
    messages: List[ChatMessageOut]
