from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
ASSETS_DIR = BASE_DIR / "assets"

app = FastAPI(title="Priyadharshini M — Portfolio API")

app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")
app.mount("/assets", StaticFiles(directory=ASSETS_DIR), name="assets")

PORTFOLIO_DATA = {
    "name": "Priyadharshini M",
    "monogram": "PM",
    "role": "Fresher",
    "location": "Trichy, Tamil Nadu",
    "email": "priyadharshini78091@gmail.com",
    "year": "2026"
    "tagline": "Building structured software, real-time coordination tools, and transparent digital systems.",
    "profile": (
        "Self-motivated fresher with strong analytical and problem-solving abilities. "
        "Eager to gain hands-on experience, enhance technical skills, and contribute "
        "effectively in a professional environment."
    ),
    "languages": ["English", "Tamil"],
    "skills": [
        {
            "name": "Python (Basic)",
            "category": "Programming",
            "level": "Foundation",
            "summary": "Core programming fundamentals, logic building, and object-oriented basics for application development.",
        },
        {
            "name": "HTML",
            "category": "Web",
            "level": "Core",
            "summary": "Semantic page structure and accessible markup for multi-page web interfaces.",
        },
        {
            "name": "CSS",
            "category": "Web",
            "level": "Core",
            "summary": "Responsive layouts, typography hierarchy, grid systems, and visual styling.",
        },
        {
            "name": "MS Office",
            "category": "Productivity",
            "level": "Practical",
            "summary": "Structured documentation, spreadsheets, and presentations for academic and project workflows.",
        },
    ],
    "projects": [
        {
            "id": "disasternet",
            "index": "01",
            "title": "DisasterNet",
            "subtitle": "Smart Crisis Rescue & Response Coordination Application",
            "tag": "Emergency Response • Hackathon Top 3",
            "description": (
                "A smart application that connects victims, rescue teams, and authorities "
                "to coordinate emergency response during disasters in real time."
            ),
            "highlights": [
                "Real-time coordination bridge between victims, rescue teams, and authorities",
                "Secured 3rd place at Innovation Trichy Hackathon (CEDI-NITT, DELMIN EXPO 2025 - 1st Edition)",
            ],
        },
        {
            "id": "digivault",
            "index": "02",
            "title": "DigiVault",
            "subtitle": "A Secure Ethereum-Based Token",
            "tag": "Blockchain • Ethereum Token",
            "description": (
                "A blockchain-based digital token built on the Ethereum network, designed to "
                "ensure secure, transparent, and decentralized transactions."
            ),
            "highlights": [
                "Built on the Ethereum network",
                "Focused on secure, transparent, and decentralized transactions",
            ],
        },
    ],
    "education": [
        {
            "period": "2022–2025",
            "location": "Trichy",
            "institution": "Shrimati Indira Gandhi College",
            "degree": "Bachelor of Computer Applications (BCA)",
            "score": "74%",
        },
        {
            "period": "2021–2022",
            "location": "Trichy",
            "institution": "St. Peter's Higher Secondary School",
            "degree": "HSC",
            "score": "75.8%",
        },
        {
            "period": "2019–2020",
            "location": "Trichy",
            "institution": "St. Peter's Higher Secondary School",
            "degree": "SSLC",
            "score": "72.2%",
        },
    ],
    "certificates": [
        {
            "title": "DisasterNet — Smart Crisis Rescue & Response Coordination Application",
            "award": "3rd Place — Innovation Trichy Hackathon",
            "organizer": "Conducted by CEDI-NITT as part of DELMIN EXPO 2025 (1st Edition)",
        }
    ],
}

PORTFOLIO_KEYWORDS = {
    "priyadharshini",
    "python",
    "developer",
    "skill",
    "skills",
    "html",
    "css",
    "ms office",
    "office",
    "project",
    "projects",
    "disasternet",
    "disaster",
    "rescue",
    "digivault",
    "ethereum",
    "token",
    "blockchain",
    "education",
    "college",
    "shrimati indira gandhi",
    "bca",
    "computer applications",
    "school",
    "st. peter",
    "hsc",
    "sslc",
    "74%",
    "75.8%",
    "72.2%",
    "certificate",
    "certificates",
    "hackathon",
    "innovation trichy",
    "cedi-nitt",
    "delmin",
    "language",
    "languages",
    "english",
    "tamil",
    "trichy",
    "contact",
    "email",
    "phone",
    "resume",
    "profile",
    "about",
    "fresher",
}


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=500)


class ChatResponse(BaseModel):
    status: Literal["ok", "error"]
    answer: str
    error_code: str | None = None


def answer_portfolio_question(raw_query: str) -> ChatResponse:
    q = raw_query.strip().lower()
    if not any(kw in q for kw in PORTFOLIO_KEYWORDS):
        return ChatResponse(
            status="error",
            error_code="OUT_OF_SCOPE_QUERY",
            answer=(
                "Error [OUT_OF_SCOPE_QUERY]: I can only answer questions about "
                "Priyadharshini M's portfolio, skills, projects (DisasterNet, DigiVault), "
                "education, hackathon achievement, languages, or contact details."
            ),
        )

    replies: list[str] = []

    if any(w in q for w in ("profile", "about", "who", "fresher", "priyadharshini", "role", "developer")):
        replies.append(
            f"{PORTFOLIO_DATA['name']} is an {PORTFOLIO_DATA['role']} based in {PORTFOLIO_DATA['location']}. "
            f"{PORTFOLIO_DATA['profile']}"
        )

    if any(w in q for w in ("skill", "python", "html", "css", "office", "tech")):
        skill_names = ", ".join(s["name"] for s in PORTFOLIO_DATA["skills"])
        replies.append(f"Skills listed on the resume: {skill_names}.")

    if any(w in q for w in ("disasternet", "disaster", "rescue", "crisis")):
        d = PORTFOLIO_DATA["projects"][0]
        replies.append(f"{d['title']} ({d['subtitle']}): {d['description']}")

    if any(w in q for w in ("digivault", "ethereum", "token", "blockchain")):
        v = PORTFOLIO_DATA["projects"][1]
        replies.append(f"{v['title']} ({v['subtitle']}): {v['description']}")

    if "project" in q and not replies:
        p_summary = "; ".join(f"{p['title']} — {p['subtitle']}" for p in PORTFOLIO_DATA["projects"])
        replies.append(f"Projects: {p_summary}.")

    if any(w in q for w in ("education", "college", "school", "bca", "hsc", "sslc", "indira gandhi", "peter")):
        edu_summary = " | ".join(
            f"{e['degree']} at {e['institution']} ({e['period']}, {e['score']})"
            for e in PORTFOLIO_DATA["education"]
        )
        replies.append(f"Education: {edu_summary}.")

    if any(w in q for w in ("certificate", "hackathon", "trichy", "cedi", "delmin", "award", "3rd")):
        c = PORTFOLIO_DATA["certificates"][0]
        replies.append(f"Certificate: {c['award']} for {c['title']} — {c['organizer']}.")

    if any(w in q for w in ("language", "english", "tamil")):
        replies.append(f"Languages known: {', '.join(PORTFOLIO_DATA['languages'])}.")

    if any(w in q for w in ("contact", "email", "phone", "call", "reach", "location")):
        replies.append(
            f"Contact: {PORTFOLIO_DATA['email']} | Phone: {PORTFOLIO_DATA['phone']} | "
            f"Location: {PORTFOLIO_DATA['location']}."
        )

    if "resume" in q and not replies:
        replies.append(
            "Priyadharshini M's resume covers BCA (2022–2025, 74%), HSC (75.8%), SSLC (72.2%), "
            "skills in Python  - Basic, HTML, CSS, and MS Office, projects DisasterNet and DigiVault, "
            "and a 3rd-place win at the Innovation Trichy Hackathon (DELMIN EXPO 2025)."
        )

    if not replies:
        replies.append(
            "Ask me about Priyadharshini M's skills (Python - Basic, HTML, CSS, MS Office), "
            "projects (DisasterNet, DigiVault), education, hackathon certificate, languages, or contact info."
        )

    return ChatResponse(status="ok", answer=" ".join(replies))


@app.get("/api/portfolio")
def get_portfolio():
    return PORTFOLIO_DATA


@app.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(payload: ChatRequest):
    result = answer_portfolio_question(payload.message)
    if result.status == "error":
        return JSONResponse(status_code=400, content=result.model_dump())
    return result


def _serve_html(filename: str) -> FileResponse:
    file_path = FRONTEND_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Page not found")
    return FileResponse(file_path)


@app.get("/")
def page_home():
    return _serve_html("index.html")


@app.get("/about")
def page_about():
    return _serve_html("about.html")


@app.get("/skills")
def page_skills():
    return _serve_html("skills.html")


@app.get("/projects")
def page_projects():
    return _serve_html("projects.html")


@app.get("/resume")
def page_resume():
    return _serve_html("resume.html")


@app.get("/contact")
def page_contact():
    return _serve_html("contact.html")