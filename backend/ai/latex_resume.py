"""
LaTeX resume utilities: template generation, diagnostics-aware compilation,
and lightweight AI-style section improvements.
"""
from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import tempfile
from typing import Any, Dict, List, Optional


def _tex_escape(text: str) -> str:
    if not text:
        return ""
    escaped = text
    replacements = {
        "\\": r"\\textbackslash{}",
        "&": r"\\&",
        "%": r"\\%",
        "$": r"\\$",
        "#": r"\\#",
        "_": r"\\_",
        "{": r"\\{",
        "}": r"\\}",
        "~": r"\\textasciitilde{}",
        "^": r"\\textasciicircum{}",
    }
    for old, new in replacements.items():
        escaped = escaped.replace(old, new)
    return escaped


def _list_lines(raw: str) -> List[str]:
    return [line.strip() for line in (raw or "").split("\n") if line.strip()]


def _build_summary_section(summary: str) -> str:
    if not summary:
        return ""
    return "\\section*{Professional Summary}\n" + _tex_escape(summary) + "\n"


def _build_education_section(university: str, degree: str, cgpa: float) -> str:
    if not university and not degree:
        return ""
    out = ["\\section*{Education}"]
    title = _tex_escape(degree or "Degree")
    if university:
        title += " \\hfill \\textit{" + _tex_escape(university) + "}"
    out.append(title)
    if cgpa and cgpa > 0:
        out.append("\\\\ CGPA: " + str(cgpa))
    return "\n".join(out) + "\n"


def _build_inline_section(title: str, csv_text: str) -> str:
    values = [item.strip() for item in (csv_text or "").split(",") if item.strip()]
    if not values:
        return ""
    escaped = ", ".join(_tex_escape(value) for value in values)
    return f"\\section*{{{title}}}\n{escaped}\n"


def _build_bullet_section(title: str, raw_text: str) -> str:
    lines = _list_lines(raw_text)
    if not lines:
        return ""
    out = [f"\\section*{{{title}}}", "\\begin{itemize}"]
    for line in lines:
        out.append("  \\item " + _tex_escape(line))
    out.append("\\end{itemize}")
    return "\n".join(out) + "\n"


def _template_minimal(data: Dict[str, str]) -> str:
    return (
        "\\documentclass[11pt,a4paper]{article}\n"
        "\\usepackage[margin=0.7in]{geometry}\n"
        "\\usepackage{enumitem}\n"
        "\\usepackage{titlesec}\n"
        "\\usepackage[hidelinks]{hyperref}\n"
        "\\usepackage{parskip}\n"
        "\\pagestyle{empty}\n"
        "\\titleformat{\\section}{\\large\\bfseries\\uppercase}{}{0em}{}[\\titlerule]\n"
        "\\titlespacing{\\section}{0pt}{12pt}{6pt}\n"
        "\\setlist[itemize]{nosep,left=0pt,label=\\textbullet}\n"
        "\\begin{document}\n"
        "\\begin{center}\n"
        f"{{\\LARGE\\bfseries {data['name']}}}\\\\[4pt]\n"
        f"{data['contact_line']}\n"
        "\\end{center}\n"
        f"{data['sections_tex']}\n"
        "\\end{document}\n"
    )


def _template_modern(data: Dict[str, str]) -> str:
    return (
        "\\documentclass[11pt,a4paper]{article}\n"
        "\\usepackage[margin=0.6in]{geometry}\n"
        "\\usepackage{enumitem}\n"
        "\\usepackage{titlesec}\n"
        "\\usepackage[hidelinks]{hyperref}\n"
        "\\usepackage{xcolor}\n"
        "\\definecolor{accent}{RGB}{40,61,120}\n"
        "\\pagestyle{empty}\n"
        "\\titleformat{\\section}{\\large\\bfseries\\color{accent}\\uppercase}{}{0em}{}[\\color{accent}\\titlerule]\n"
        "\\titlespacing{\\section}{0pt}{14pt}{6pt}\n"
        "\\setlist[itemize]{nosep,left=0pt,label=$\\circ$}\n"
        "\\begin{document}\n"
        "\\begin{center}\n"
        f"{{\\Huge\\bfseries\\color{{accent}} {data['name']}}}\\\\[6pt]\n"
        f"\\small {data['contact_line']}\n"
        "\\end{center}\n"
        f"{data['sections_tex']}\n"
        "\\end{document}\n"
    )


def _template_academic(data: Dict[str, str]) -> str:
    return (
        "\\documentclass[11pt,a4paper]{article}\n"
        "\\usepackage[margin=0.75in]{geometry}\n"
        "\\usepackage{enumitem}\n"
        "\\usepackage{titlesec}\n"
        "\\usepackage[hidelinks]{hyperref}\n"
        "\\pagestyle{empty}\n"
        "\\titleformat{\\section}{\\Large\\scshape}{}{0em}{}[\\titlerule]\n"
        "\\titlespacing{\\section}{0pt}{16pt}{8pt}\n"
        "\\setlist[itemize]{nosep,left=0pt,label=--}\n"
        "\\begin{document}\n"
        "\\begin{center}\n"
        f"{{\\LARGE\\scshape {data['name']}}}\\\\[4pt]\n"
        f"\\textit{{{_tex_escape(data.get('domain', ''))}}}\\\\[2pt]\n"
        f"\\small {data['contact_line']}\n"
        "\\end{center}\n"
        f"{data['sections_tex']}\n"
        "\\end{document}\n"
    )


def _template_industry(data: Dict[str, str]) -> str:
    return (
        "\\documentclass[11pt,a4paper]{article}\n"
        "\\usepackage[top=0.5in,bottom=0.5in,left=0.6in,right=0.6in]{geometry}\n"
        "\\usepackage{enumitem}\n"
        "\\usepackage{titlesec}\n"
        "\\usepackage[hidelinks]{hyperref}\n"
        "\\usepackage{xcolor}\n"
        "\\definecolor{primary}{RGB}{30,78,170}\n"
        "\\pagestyle{empty}\n"
        "\\titleformat{\\section}{\\normalsize\\bfseries\\color{primary}\\uppercase}{}{0em}{}[\\color{primary}\\titlerule]\n"
        "\\titlespacing{\\section}{0pt}{10pt}{4pt}\n"
        "\\setlist[itemize]{nosep,left=0pt,label=\\textbullet,itemsep=1pt}\n"
        "\\begin{document}\n"
        "\\noindent\n"
        f"{{\\Large\\bfseries {data['name']}}}\\hfill\\small {data['contact_line']}\n"
        "\\vspace{6pt}\\hrule height 0.8pt\\vspace{8pt}\n"
        f"{data['sections_tex']}\n"
        "\\end{document}\n"
    )

def _template_professional(data: Dict[str, str]) -> str:
    return (
        "\\documentclass[10pt,a4paper]{article}\n"
        "\\usepackage[margin=0.5in]{geometry}\n"
        "\\usepackage{enumitem}\n"
        "\\usepackage{titlesec}\n"
        "\\usepackage[hidelinks]{hyperref}\n"
        "\\usepackage{xcolor}\n"
        "\\definecolor{slate}{RGB}{30,41,59}\n"
        "\\pagestyle{empty}\n"
        "\\titleformat{\\section}{\\normalsize\\bfseries\\uppercase}{}{0em}{}[\\titlerule]\n"
        "\\titlespacing{\\section}{0pt}{10pt}{5pt}\n"
        "\\setlist[itemize]{noitemsep,topsep=0pt,left=1.5em,label=\\textbullet}\n"
        "\\begin{document}\n"
        "\\begin{center}\n"
        f"{{\\Huge\\bfseries {data['name']}}}\\\\[5pt]\n"
        f"{data['contact_line']}\n"
        "\\end{center}\n"
        "\\vspace{-8pt}\n"
        f"{data['sections_tex']}\n"
        "\\end{document}\n"
    )


TEMPLATES = {
    "minimal": {
        "label": "Minimal Clean",
        "description": "Simple ATS-friendly layout for most internship applications.",
        "icon": "M",
        "builder": _template_minimal,
    },
    "modern": {
        "label": "Modern Professional",
        "description": "Modern headers and polished spacing for professional roles.",
        "icon": "P",
        "builder": _template_modern,
    },
    "academic": {
        "label": "Academic CV",
        "description": "Research oriented style for graduate and academic applications.",
        "icon": "A",
        "builder": _template_academic,
    },
    "industry": {
        "label": "Industry Resume",
        "description": "Compact format with strong section hierarchy for corporate roles.",
        "icon": "I",
        "builder": _template_industry,
    },
    "professional": {
        "label": "Overleaf Professional",
        "description": "The gold standard for software engineer resumes. Clean, dense, and ATS-optimized.",
        "icon": "O",
        "builder": _template_professional,
    },
}


def list_templates() -> List[Dict[str, str]]:
    return [
        {
            "key": key,
            "label": value["label"],
            "description": value["description"],
            "icon": value["icon"],
        }
        for key, value in TEMPLATES.items()
    ]


def generate_latex_resume(
    full_name: str = "",
    email: str = "",
    university: str = "",
    degree: str = "",
    cgpa: float = 0.0,
    skills: str = "",
    interests: str = "",
    preferred_domain: str = "",
    bio: str = "",
    experience: str = "",
    projects: str = "",
    certifications: str = "",
    template: str = "minimal",
) -> Dict[str, Any]:
    template_key = (template or "minimal").strip().lower()
    if template_key not in TEMPLATES:
        template_key = "minimal"

    sections = [
        _build_summary_section(bio),
        _build_education_section(university, degree, cgpa),
        _build_inline_section("Technical Skills", skills),
        _build_bullet_section("Experience", experience),
        _build_bullet_section("Projects", projects),
        _build_bullet_section("Certifications", certifications),
        _build_inline_section("Interests", interests),
    ]

    contact_parts = []
    if email:
        contact_parts.append(r"\\href{mailto:" + email + "}{" + _tex_escape(email) + "}")

    data = {
        "name": _tex_escape(full_name or "Your Name"),
        "contact_line": " $|$ ".join(contact_parts),
        "sections_tex": "\n".join(section for section in sections if section.strip()),
        "domain": preferred_domain or "",
    }

    template_data = TEMPLATES[template_key]
    latex_code = template_data["builder"](data)

    return {
        "latex_code": latex_code,
        "template": template_key,
        "template_label": template_data["label"],
        "available_templates": list_templates(),
    }


def _parse_latex_log(log_text: str) -> Dict[str, Any]:
    errors: List[Dict[str, Any]] = []
    warnings: List[str] = []
    lines = log_text.splitlines()

    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("!"):
            message = stripped[1:].strip() or "LaTeX compilation error"
            line_no: Optional[int] = None
            context = ""

            for offset in range(1, 5):
                if idx + offset >= len(lines):
                    break
                match = re.search(r"l\\.(\\d+)\\s*(.*)", lines[idx + offset])
                if match:
                    line_no = int(match.group(1))
                    context = match.group(2).strip()
                    break

            errors.append({"line": line_no, "message": message, "context": context})

        if "LaTeX Warning:" in stripped:
            warning = stripped.split("LaTeX Warning:", 1)[1].strip()
            if warning and warning not in warnings:
                warnings.append(warning)

    return {"errors": errors, "warnings": warnings}


def compile_latex_with_diagnostics(latex_code: str) -> Dict[str, Any]:
    pdflatex = shutil.which("pdflatex")
    if not pdflatex:
        return {
            "success": False,
            "pdf_bytes": None,
            "errors": [{"line": None, "message": "pdflatex is not installed on the server.", "context": ""}],
            "warnings": [],
            "engine": "missing",
        }

    with tempfile.TemporaryDirectory(prefix="latex_resume_") as work_dir:
        tex_path = os.path.join(work_dir, "resume.tex")
        pdf_path = os.path.join(work_dir, "resume.pdf")
        log_path = os.path.join(work_dir, "resume.log")

        with open(tex_path, "w", encoding="utf-8") as handle:
            handle.write(latex_code)

        run_error = None
        for _ in range(2):
            try:
                subprocess.run(
                    [pdflatex, "-interaction=nonstopmode", "-file-line-error", "resume.tex"],
                    cwd=work_dir,
                    capture_output=True,
                    text=True,
                    timeout=45,
                    check=False,
                )
            except (subprocess.TimeoutExpired, OSError) as exc:
                run_error = str(exc)
                break

        log_text = ""
        if os.path.exists(log_path):
            with open(log_path, "r", encoding="utf-8", errors="ignore") as handle:
                log_text = handle.read()

        parsed = _parse_latex_log(log_text)

        if run_error:
            parsed["errors"].append({"line": None, "message": run_error, "context": ""})

        if os.path.exists(pdf_path):
            with open(pdf_path, "rb") as handle:
                return {
                    "success": True,
                    "pdf_bytes": handle.read(),
                    "errors": parsed["errors"],
                    "warnings": parsed["warnings"],
                    "engine": "pdflatex",
                }

        if not parsed["errors"]:
            parsed["errors"].append(
                {
                    "line": None,
                    "message": "LaTeX compilation failed without a clear error message.",
                    "context": "",
                }
            )

        return {
            "success": False,
            "pdf_bytes": None,
            "errors": parsed["errors"],
            "warnings": parsed["warnings"],
            "engine": "pdflatex",
        }


def compile_latex_to_pdf(latex_code: str) -> Optional[bytes]:
    result = compile_latex_with_diagnostics(latex_code)
    if result["success"]:
        return result["pdf_bytes"]
    return None


def generate_section_snippet(section_type: str, title: str = "") -> str:
    kind = (section_type or "").strip().lower()
    section_title = title.strip() or kind.title() or "Section"

    if kind == "experience":
        return (
            "\\section*{Experience}\n"
            "\\begin{itemize}\n"
            "  \\item \\textbf{Intern} - Company Name \\hfill 2025 -- 2026\n"
            "  \\begin{itemize}\n"
            "    \\item Improved a key workflow and reduced processing time by 25%.\n"
            "    \\item Built internal tools used by 3 teams.\n"
            "  \\end{itemize}\n"
            "\\end{itemize}\n"
        )

    if kind == "projects":
        return (
            "\\section*{Projects}\n"
            "\\begin{itemize}\n"
            "  \\item \\textbf{Project Title} | Python, FastAPI, React\n"
            "  \\begin{itemize}\n"
            "    \\item Developed an end-to-end feature with measurable impact.\n"
            "    \\item Deployed and monitored production usage.\n"
            "  \\end{itemize}\n"
            "\\end{itemize}\n"
        )

    if kind == "education":
        return (
            "\\section*{Education}\n"
            "\\textbf{Bachelor of Technology in Computer Science} \\hfill \\textit{University Name}\n"
            "\\\\ CGPA: 8.6\n"
        )

    if kind == "skills":
        return "\\section*{Technical Skills}\nPython, SQL, Machine Learning, React, Docker\n"

    return f"\\section*{{{_tex_escape(section_title)}}}\n% Add your content here.\n"


def improve_section_text(section_name: str, content: str, target_role: str = "") -> Dict[str, Any]:
    lines = _list_lines(content)
    if not lines:
        return {
            "improved_text": content,
            "latex_snippet": generate_section_snippet(section_name),
            "tips": ["Add at least one achievement sentence before running improvement."],
        }

    verbs = [
        "Designed",
        "Developed",
        "Implemented",
        "Optimized",
        "Automated",
        "Led",
        "Delivered",
    ]

    improved_lines: List[str] = []
    for idx, line in enumerate(lines):
        sentence = line.strip()
        if not sentence:
            continue

        sentence_no_bullet = sentence.lstrip("-* ")
        starts_with_verb = bool(re.match(r"^(designed|developed|implemented|optimized|automated|led|delivered|built|created)\\b", sentence_no_bullet, re.IGNORECASE))

        if not starts_with_verb:
            sentence_no_bullet = f"{verbs[idx % len(verbs)]} {sentence_no_bullet[0].lower() + sentence_no_bullet[1:] if len(sentence_no_bullet) > 1 else sentence_no_bullet}"

        if not re.search(r"\\d", sentence_no_bullet):
            sentence_no_bullet += "; improved outcomes by measurable percentage."

        if target_role:
            sentence_no_bullet += f" Relevant for {target_role}."

        improved_lines.append(sentence_no_bullet)

    latex_lines = "\\n".join(f"  \\item {_tex_escape(line)}" for line in improved_lines)
    latex_snippet = (
        f"\\section*{{{_tex_escape(section_name.title() or 'Section')}}}\\n"
        "\\begin{itemize}\\n"
        f"{latex_lines}\\n"
        "\\end{itemize}\\n"
    )

    return {
        "improved_text": "\n".join(improved_lines),
        "latex_snippet": latex_snippet,
        "tips": [
            "Use strong action verbs at the start of each bullet.",
            "Include at least one metric per bullet for credibility.",
            "Keep each bullet focused on outcome and impact.",
        ],
    }


def generate_html_preview(
    full_name: str = "",
    email: str = "",
    university: str = "",
    degree: str = "",
    cgpa: float = 0.0,
    skills: str = "",
    interests: str = "",
    preferred_domain: str = "",
    bio: str = "",
    experience: str = "",
    projects: str = "",
    certifications: str = "",
    template: str = "minimal",
) -> str:
    escaped_name = html.escape(full_name or "Your Name")
    escaped_email = html.escape(email or "")

    def to_list(raw: str) -> str:
        items = _list_lines(raw)
        if not items:
            return ""
        return "<ul>" + "".join(f"<li>{html.escape(item)}</li>" for item in items) + "</ul>"

    sections: List[str] = []
    if bio:
        sections.append("<h2>Professional Summary</h2><p>" + html.escape(bio) + "</p>")

    if degree or university:
        education = "<h2>Education</h2><p><strong>{}</strong> <em>{}</em></p>".format(
            html.escape(degree or "Degree"),
            html.escape(university or "University"),
        )
        if cgpa and cgpa > 0:
            education += f"<p>CGPA: {cgpa}</p>"
        sections.append(education)

    if skills:
        sections.append("<h2>Technical Skills</h2><p>" + html.escape(skills) + "</p>")

    if experience:
        sections.append("<h2>Experience</h2>" + to_list(experience))

    if projects:
        sections.append("<h2>Projects</h2>" + to_list(projects))

    if certifications:
        sections.append("<h2>Certifications</h2>" + to_list(certifications))

    if interests:
        sections.append("<h2>Interests</h2><p>" + html.escape(interests) + "</p>")

    body = "".join(sections)

    return f"""<!doctype html>
<html>
<head>
<meta charset=\"utf-8\" />
<style>
@page {{ size: A4; margin: 0.7in; }}
body {{ font-family: 'Times New Roman', serif; font-size: 11pt; color: #222; margin: 0.7in; }}
h1 {{ text-align: center; margin-bottom: 2px; }}
.contact {{ text-align: center; color: #555; font-size: 10pt; margin-bottom: 12px; }}
h2 {{ text-transform: uppercase; border-bottom: 1px solid #333; font-size: 12pt; margin-top: 16px; margin-bottom: 6px; }}
p {{ margin: 0 0 4px; }}
ul {{ margin: 0; padding-left: 18px; }}
li {{ margin-bottom: 3px; }}
</style>
</head>
<body>
<h1>{escaped_name}</h1>
<div class=\"contact\">{escaped_email}</div>
{body}
</body>
</html>"""
