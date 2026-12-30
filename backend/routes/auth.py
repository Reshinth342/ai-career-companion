import secrets
from fastapi import Request, Response, APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import models, schemas, auth
from database import get_db

router = APIRouter(prefix="/api/auth", tags=["Auth"])


@router.post("/register", response_model=schemas.TokenResponse)
def register(req: schemas.RegisterRequest, db: Session = Depends(get_db)):
    if req.email.casefold() == "admin@internhub.com":
        raise HTTPException(status_code=400, detail="Email unavailable")
    if len(req.password) < 12 or len(req.password.encode("utf8")) > 72:
        raise HTTPException(status_code=400, detail="Use at least 12 characters and at most 72 UTF-8 bytes.")
    existing = db.query(models.User).filter(models.User.email == req.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed = auth.hash_password(req.password)
    user = models.User(email=req.email, hashed_password=hashed, role="student")
    db.add(user)
    db.commit()
    db.refresh(user)

    # Auto-create empty student profile
    if req.role == "student":
        profile = models.StudentProfile(user_id=user.id)
        db.add(profile)
        db.commit()

    token = auth.create_access_token({"sub": str(user.id)})
    return schemas.TokenResponse(access_token=token, role=user.role, user_id=user.id)


@router.post("/login", response_model=schemas.TokenResponse)
def login(req: schemas.LoginRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == req.email).first()
    
    if not auth.account_enabled(user) or not auth.verify_password(req.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password")

    token = auth.create_access_token({"sub": str(user.id)})
    return schemas.TokenResponse(access_token=token, role=user.role, user_id=user.id)


@router.get("/me")
def me(current_user: models.User = Depends(auth.get_current_user)):
    return {"id": current_user.id, "email": current_user.email, "role": current_user.role}


# ── Google OAuth 2.0 ──────────────────────────────────────────────────────────
import os
import httpx

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID", "")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET", "")
GOOGLE_REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI", "http://localhost:8000/api/auth/google/callback")


@router.get("/google/url")
def google_login_url(response: Response):
    """Return Google OAuth authorization URL."""
    if not GOOGLE_CLIENT_ID or not GOOGLE_CLIENT_SECRET:
        raise HTTPException(status_code=501, detail="Google OAuth not configured. Set GOOGLE_CLIENT_ID env variable.")
    state = secrets.token_urlsafe(32)
    response.set_cookie("oauth_state", state, max_age=600, httponly=True, samesite="lax",
                        secure=GOOGLE_REDIRECT_URI.startswith("https://"), path="/api/auth/google")
    response.headers["Cache-Control"] = "no-store"
    url = (
        "https://accounts.google.com/o/oauth2/v2/auth"
        f"?client_id={GOOGLE_CLIENT_ID}"
        f"&redirect_uri={GOOGLE_REDIRECT_URI}"
        "&response_type=code"
        "&scope=openid%20email%20profile"
        f"&state={state}"
    )
    return {"url": url}


@router.get("/google/callback")
async def google_callback(request: Request, code: str, state: str, db: Session = Depends(get_db)):
    """Handle Google OAuth callback: exchange code for tokens, create/login user."""
    if not GOOGLE_CLIENT_ID or not GOOGLE_CLIENT_SECRET:
        raise HTTPException(status_code=501, detail="Google OAuth not configured")

    expected = request.cookies.get("oauth_state")
    if not expected or not secrets.compare_digest(state.encode(), expected.encode()):
        raise HTTPException(status_code=400, detail="Restart Google sign-in")
    # Exchange authorization code for tokens
    async with httpx.AsyncClient() as client:
        token_res = await client.post("https://oauth2.googleapis.com/token", data={
            "code": code,
            "client_id": GOOGLE_CLIENT_ID,
            "client_secret": GOOGLE_CLIENT_SECRET,
            "redirect_uri": GOOGLE_REDIRECT_URI,
            "grant_type": "authorization_code",
        })
        if token_res.status_code != 200:
            raise HTTPException(status_code=400, detail="Failed to exchange code with Google")
        tokens = token_res.json()

        # Get user info
        userinfo_res = await client.get(
            "https://www.googleapis.com/oauth2/v2/userinfo",
            headers={"Authorization": f"Bearer {tokens['access_token']}"},
        )
        if userinfo_res.status_code != 200:
            raise HTTPException(status_code=400, detail="Failed to get user info from Google")
        guser = userinfo_res.json()

    email = guser.get("email")
    name = guser.get("name", "")
    picture = guser.get("picture", "")

    if not email or guser.get("verified_email") is not True:
        raise HTTPException(status_code=400, detail="Google account has no email")

    # Find or create user
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        # Create new user with random password (they'll use Google login)
        hashed = auth.hash_password(secrets.token_urlsafe(32))
        user = models.User(email=email, hashed_password=hashed, role="student")
        db.add(user)
        db.commit()
        db.refresh(user)
        # Create profile with Google name
        profile = models.StudentProfile(user_id=user.id, full_name=name)
        db.add(profile)
        db.commit()

    if not auth.account_enabled(user) or user.role != "student":
        raise HTTPException(status_code=403, detail="Google sign-in unavailable for this account")
    # Generate JWT
    token = auth.create_access_token({"sub": str(user.id)})

    from fastapi.responses import RedirectResponse
    response = RedirectResponse(url=f"/index.html#token={token}&role={user.role}&userId={user.id}")
    response.delete_cookie("oauth_state", path="/api/auth/google")
    response.headers["Cache-Control"] = "no-store"
    return response
