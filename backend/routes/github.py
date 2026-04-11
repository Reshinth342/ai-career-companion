"""
GitHub Analyzer route.
"""
from fastapi import APIRouter, Depends
import schemas, auth
from ai.github_analyzer import analyze_github

router = APIRouter(prefix="/api/github", tags=["GitHub"])


@router.get("/analyze/{username}", response_model=schemas.GitHubAnalysisResponse)
def analyze_github_profile(
    username: str,
    current_user=Depends(auth.get_current_user),
):
    result = analyze_github(username)
    if "error" in result:
        return schemas.GitHubAnalysisResponse(
            username=username, name=username, avatar_url="",
            public_repos=0, followers=0, languages=[],
            extracted_skills=[], total_stars=0, total_forks=0,
            activity_level="Unknown", skill_summary=result["error"],
        )
    return schemas.GitHubAnalysisResponse(**result)
