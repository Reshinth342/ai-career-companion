"""Resume routes: resume generation, scoring, LaTeX studio, and improvement APIs."""
from __future__ import annotations

import base64
import os
from typing import Any, Dict

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from sqlalchemy.orm import Session

import auth
import models
import schemas
from ai.latex_resume import (
    compile_latex_to_pdf,
    compile_latex_with_diagnostics,
    generate_html_preview,
    generate_latex_resume,
    generate_section_snippet,
    improve_section_text,
    list_templates,
)
from ai.resume_advanced import (
    analyze_uploaded_resume,
    customize_for_role,
    enhance_bullet_points,
    generate_multilang_resume,
    generate_portfolio_html,
    generate_resume_versions,
    get_domain_template,
    personalize_for_company,
    simulate_recruiter_scan,
)
from ai.resume_builder import compute_ats_score, enhance_resume, generate_resume_html
from database import get_db


router = APIRouter(prefix="/api/resume", tags=["Resume"])


def _get_profile(current_user: models.User, db: Session) -> models.StudentProfile:
    profile = db.query(models.StudentProfile).filter(
        models.StudentProfile.user_id == current_user.id
    ).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found. Complete your profile first.")
    return profile


def _resume_text_from_profile(profile: models.StudentProfile) -> str:
    if profile.resume_path:
        root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        uploads_dir = os.path.join(root_dir, "uploads", "resumes")
        filename = os.path.basename(profile.resume_path)
        path = os.path.join(uploads_dir, filename)
        if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8", errors="ignore") as handle:
                    data = handle.read()
                    if data.strip():
                        return data
            except OSError:
                pass

    parts = []
    if profile.full_name:
        parts.append(profile.full_name)
    if profile.bio:
        parts.append(profile.bio)
    if profile.skills:
        parts.append(f"Skills: {profile.skills}")
    if profile.university or profile.degree:
        parts.append(f"Education: {profile.degree or ''} at {profile.university or ''}".strip())
    if profile.interests:
        parts.append(f"Interests: {profile.interests}")
    return "\n".join(parts)


def _latex_kwargs(
    profile: models.StudentProfile,
    current_user: models.User,
    data: schemas.LaTeXResumeRequest,
) -> Dict[str, Any]:
    return {
        "full_name": data.full_name or profile.full_name or "",
        "email": data.email or current_user.email or "",
        "university": data.university or profile.university or "",
        "degree": data.degree or profile.degree or "",
        "cgpa": data.cgpa if data.cgpa > 0 else (profile.cgpa or 0.0),
        "skills": data.skills or profile.skills or "",
        "interests": data.interests or profile.interests or "",
        "preferred_domain": data.preferred_domain or profile.preferred_domain or "",
        "bio": data.bio or profile.bio or "",
        "experience": data.experience or "",
        "projects": data.projects or "",
        "certifications": data.certifications or "",
        "template": data.template,
    }


@router.get("/generate")
def generate_resume(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    html = generate_resume_html(
        full_name=profile.full_name or "",
        email=current_user.email or "",
        university=profile.university or "",
        degree=profile.degree or "",
        cgpa=profile.cgpa or 0.0,
        skills=profile.skills or "",
        interests=profile.interests or "",
        preferred_domain=profile.preferred_domain or "",
        bio=profile.bio or "",
    )
    return {"html": html}


@router.post("/generate")
def generate_resume_post(
    body: schemas.ResumeGenerateRequest | None = None,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    html = generate_resume_html(
        full_name=profile.full_name or "",
        email=current_user.email or "",
        university=profile.university or "",
        degree=profile.degree or "",
        cgpa=profile.cgpa or 0.0,
        skills=profile.skills or "",
        interests=profile.interests or "",
        preferred_domain=profile.preferred_domain or "",
        bio=profile.bio or "",
        experience=(body.experience if body else "") or "",
        projects=(body.projects if body else "") or "",
        certifications=(body.certifications if body else "") or "",
    )
    return {"html": html}


@router.get("/ats-score", response_model=schemas.ATSScoreResponse)
def ats_score(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    result = compute_ats_score(
        full_name=profile.full_name or "",
        email=current_user.email or "",
        university=profile.university or "",
        degree=profile.degree or "",
        cgpa=profile.cgpa or 0.0,
        skills=profile.skills or "",
        bio=profile.bio or "",
        resume_skills=profile.resume_skills or "",
    )
    return schemas.ATSScoreResponse(**result)


@router.get("/ats", response_model=schemas.ATSScoreResponse)
def ats_score_alias(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    return ats_score(current_user=current_user, db=db)


@router.post("/enhance", response_model=schemas.ResumeEnhanceResponse)
def enhance(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    result = enhance_resume(
        full_name=profile.full_name or "",
        bio=profile.bio or "",
        skills=profile.skills or "",
        preferred_domain=profile.preferred_domain or "",
    )
    return schemas.ResumeEnhanceResponse(**result)


@router.post("/improve", response_model=schemas.ResumeEnhanceResponse)
def improve_resume(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    return enhance(current_user=current_user, db=db)


@router.get("/domain-template", response_model=schemas.DomainTemplateResponse)
def domain_template(
    domain: str = "",
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    selected = domain or profile.preferred_domain or "IT"
    result = get_domain_template(selected)
    return schemas.DomainTemplateResponse(**result)


@router.get("/versions", response_model=schemas.ResumeVersionsResponse)
def resume_versions(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    result = generate_resume_versions(profile)
    return schemas.ResumeVersionsResponse(**result)


@router.post("/bullet-points", response_model=schemas.BulletPointsResponse)
def bullet_points(
    data: schemas.BulletPointsRequest,
    _: models.User = Depends(auth.get_current_user),
):
    result = enhance_bullet_points(data.texts, data.domain)
    return schemas.BulletPointsResponse(**result)


@router.post("/enhance-bullets")
def bullet_points_alias(
    data: Dict[str, Any],
    _: models.User = Depends(auth.get_current_user),
):
    texts = data.get("bullet_points") or data.get("texts") or []
    role_or_domain = data.get("target_role") or data.get("domain") or ""
    result = enhance_bullet_points(texts, role_or_domain)
    return {
        "enhanced_bullets": [item["enhanced"] for item in result.get("bullets", [])],
        "bullets": result.get("bullets", []),
        "total": result.get("total", 0),
    }


@router.get("/portfolio")
def portfolio(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    html = generate_portfolio_html(profile, email=current_user.email or "")
    return {"html": html}


@router.get("/recruiter-sim", response_model=schemas.RecruiterSimResponse)
def recruiter_sim(
    target_role: str = "",
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    result = simulate_recruiter_scan(
        full_name=profile.full_name or "",
        email=current_user.email or "",
        university=profile.university or "",
        degree=profile.degree or "",
        cgpa=profile.cgpa or 0.0,
        skills=profile.skills or "",
        bio=profile.bio or "",
        target_role=target_role,
    )
    return schemas.RecruiterSimResponse(**result)


@router.post("/personalize", response_model=schemas.PersonalizeResponse)
def personalize(
    data: schemas.PersonalizeRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    result = personalize_for_company(profile, data.company, data.role)
    return schemas.PersonalizeResponse(**result)


@router.get("/multilang", response_model=schemas.MultiLangResumeResponse)
def multilang(
    language: str = "english",
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    result = generate_multilang_resume(profile, language, email=current_user.email or "")
    return schemas.MultiLangResumeResponse(**result)


@router.post("/role-customize", response_model=schemas.RoleCustomizeResponse)
def role_customize(
    data: schemas.RoleCustomizeRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    result = customize_for_role(profile, data.target_role)
    return schemas.RoleCustomizeResponse(**result)


@router.get("/analyze", response_model=schemas.ResumeAnalysisResponse)
def analyze_resume(
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    resume_text = _resume_text_from_profile(profile)
    result = analyze_uploaded_resume(
        resume_text=resume_text,
        full_name=profile.full_name or "",
        skills=profile.skills or "",
        preferred_domain=profile.preferred_domain or "",
    )
    return schemas.ResumeAnalysisResponse(**result)


@router.post("/latex", response_model=schemas.LaTeXResumeResponse)
def latex_resume(
    data: schemas.LaTeXResumeRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    result = generate_latex_resume(**_latex_kwargs(profile, current_user, data))
    return schemas.LaTeXResumeResponse(**result)


@router.post("/latex/compile", response_model=schemas.LaTeXCompileResponse)
def latex_compile(
    data: schemas.LaTeXCompileRequest,
    _: models.User = Depends(auth.get_current_user),
):
    result = compile_latex_with_diagnostics(data.latex_code)
    payload = schemas.LaTeXCompileResponse(
        success=result["success"],
        pdf_base64=base64.b64encode(result["pdf_bytes"]).decode("ascii") if result["success"] and result.get("pdf_bytes") else None,
        errors=[schemas.LaTeXCompileIssue(**error) for error in result.get("errors", [])],
        warnings=result.get("warnings", []),
        engine=result.get("engine", "unknown"),
    )
    return payload


@router.post("/latex/pdf")
def latex_pdf(
    data: schemas.LaTeXResumeRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    kwargs = _latex_kwargs(profile, current_user, data)
    generated = generate_latex_resume(**kwargs)

    pdf_bytes = compile_latex_to_pdf(generated["latex_code"])
    if pdf_bytes:
        filename = (profile.full_name or "resume").replace(" ", "_") + "_resume.pdf"
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'},
        )

    html_content = generate_html_preview(**kwargs)
    return Response(content=html_content, media_type="text/html")


@router.post("/latex/preview")
def latex_preview(
    data: schemas.LaTeXResumeRequest,
    current_user: models.User = Depends(auth.get_current_user),
    db: Session = Depends(get_db),
):
    profile = _get_profile(current_user, db)
    html_content = generate_html_preview(**_latex_kwargs(profile, current_user, data))
    return Response(content=html_content, media_type="text/html")


@router.get("/latex/templates", response_model=schemas.LaTeXTemplatesResponse)
def latex_templates():
    return schemas.LaTeXTemplatesResponse(templates=list_templates())


@router.post("/latex/improve-section", response_model=schemas.LaTeXImproveSectionResponse)
def latex_improve_section(
    data: schemas.LaTeXImproveSectionRequest,
    _: models.User = Depends(auth.get_current_user),
):
    improved = improve_section_text(data.section_name, data.content, target_role=data.target_role)
    return schemas.LaTeXImproveSectionResponse(**improved)


@router.post("/latex/section", response_model=schemas.LaTeXSectionGenerateResponse)
def latex_generate_section(
    data: schemas.LaTeXSectionGenerateRequest,
    _: models.User = Depends(auth.get_current_user),
):
    snippet = generate_section_snippet(data.section_type, title=data.title)
    return schemas.LaTeXSectionGenerateResponse(section_type=data.section_type, latex_snippet=snippet)
