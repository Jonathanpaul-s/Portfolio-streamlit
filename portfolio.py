# almighty_marina_rose.py
# ----------------------------------------
# "Almighty Marina Rose" — One-file Portfolio + Services + Projects + Contact
# Built for fast deployment and safe file operations (no NoneType path errors)
# ----------------------------------------

from __future__ import annotations

import json
from pathlib import Path
import datetime as dt
from typing import List, Dict, Any

import streamlit as st
import pandas as pd

# -------------------------------
# Basic App Config
# -------------------------------
st.set_page_config(
    page_title="Almighty Marina Rose — Portfolio",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------
# Safe Paths (prevents NoneType errors)
# -------------------------------
DATA_DIR = Path("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)

def _as_path(p: str | Path | None) -> Path | None:
    if p is None:
        return None
    if isinstance(p, Path):
        return p
    s = str(p).strip()
    return Path(s) if s else None

def _load_json(path_like: str | Path | None, default):
    p = _as_path(path_like)
    if p is None or not p.exists():
        return default
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except Exception:
        return default

def _save_json(path_like: str | Path | None, data) -> bool:
    p = _as_path(path_like)
    if p is None:
        st.error("Save path is None or empty — please provide a valid filename.")
        return False
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data, indent=4), encoding="utf-8")
        return True
    except Exception as e:
        st.error(f"Failed to save JSON: {e}")
        return False

def data_path(filename: str) -> Path:
    return DATA_DIR / filename

# -------------------------------
# Unique Keys
# -------------------------------
def k(name: str) -> str:
    return f"amr_{name}"

# -------------------------------
# Persistent Files
# -------------------------------
PROJECTS_FILE = data_path("projects.json")
MESSAGES_FILE = data_path("messages.json")

# Seed defaults if first run
if not PROJECTS_FILE.exists():
    demo_projects = [
        {
            "title": "Smart Farm AI (50+ features)",
            "subtitle": "Agritech platform: management, sensors, predictions",
            "badges": ["Streamlit", "Python", "AI/ML", "UI/UX"],
            "summary": "End-to-end farm assistant with inventory, irrigation, yield prediction, and disease checks.",
            "links": {
                "Live Demo": "#",
                "Code": "#",
            }
        },
        {
            "title": "AI Call Assistant",
            "subtitle": "Reduce missed calls; smart routing & transcripts",
            "badges": ["Speech", "NLP", "Automation"],
            "summary": "Intelligent call handling for businesses with analytics and follow-up reminders.",
            "links": {
                "Live Demo": "#",
                "Proposal": "#"
            }
        },
        {
            "title": "Predictive Website (Portfolio Template)",
            "subtitle": "Fast landing pages with lead capture",
            "badges": ["Web", "UI", "Fast Deploy"],
            "summary": "Lightweight, modern website templates for quick client demos & product pages.",
            "links": {
                "Live Demo": "#"
            }
        },
        {
            "title": "Rural Offline-First Business Site",
            "subtitle": "Serve areas with low connectivity",
            "badges": ["Offline", "Caching", "PWA (concept)"],
            "summary": "Optimized content & caching strategy to support sales even with unstable internet.",
            "links": {
                "Case Study": "#"
            }
        },
    ]
    _save_json(PROJECTS_FILE, demo_projects)

if not MESSAGES_FILE.exists():
    _save_json(MESSAGES_FILE, [])

# -------------------------------
# Styling (Subtle Glass + Cards)
# -------------------------------
STYLE = """
<style>
:root {
  --amr-bg: #090a0f;
  --amr-card: rgba(255,255,255,0.06);
  --amr-card-hover: rgba(255,255,255,0.10);
  --amr-ink: #e8e8f0;
  --amr-ink-dim: #c7c7d6;
  --amr-accent: #5ab0ff;
  --amr-accent-2: #66f0b5;
  --amr-danger: #ff6b6b;
  --amr-muted: #aab;
}

html, body, .stApp {
  background: radial-gradient(1200px 600px at 10% -10%, #16203a 0%, var(--amr-bg) 40%) no-repeat fixed;
  color: var(--amr-ink) !important;
}
.block-container { padding-top: 2rem; }

.amr-hero {
  padding: 2.25rem 2rem;
  border-radius: 24px;
  background: linear-gradient(135deg, rgba(102,240,181,0.08), rgba(90,176,255,0.08));
  border: 1px solid rgba(255,255,255,0.08);
  box-shadow: 0 10px 30px rgba(0,0,0,0.35), inset 0 0 25px rgba(102,240,181,0.12);
}

.amr-pill {
  display:inline-block; padding:6px 12px; margin: 4px 6px 0 0;
  border-radius: 999px; border: 1px solid rgba(255,255,255,0.15);
  background: rgba(255,255,255,0.04); font-size: 0.85rem; color: var(--amr-ink-dim);
}

.amr-cta button { border-radius: 12px !important; }

.amr-card {
  border-radius: 22px;
  padding: 18px 16px;
  background: var(--amr-card);
  border: 1px solid rgba(255,255,255,0.09);
  transition: transform .15s ease, background .15s ease, border .15s ease;
}
.amr-card:hover {
  transform: translateY(-2px);
  background: var(--amr-card-hover);
  border-color: rgba(255,255,255,0.18);
}
.amr-subtle { color: var(--amr-ink-dim); font-size: 0.95rem; }
.amr-badge {
  display:inline-block; font-size: 0.78rem; padding: 4px 8px; margin: 6px 6px 0 0;
  background: rgba(255,255,255,0.07); border: 1px solid rgba(255,255,255,0.12);
  border-radius: 999px; color: var(--amr-ink);
}
.amr-tagline {
  font-size: 1.1rem; color: var(--amr-ink-dim); margin-top: .35rem;
}
hr { border: none; height: 1px; background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent); }
</style>
"""
st.markdown(STYLE, unsafe_allow_html=True)

# -------------------------------
# Router Helpers
# -------------------------------
PAGES = ["Home", "Projects", "Services", "Skills", "Testimonials", "Contact", "Admin (Add Project)"]

if k("page") not in st.session_state:
    st.session_state[k("page")] = "Home"

def nav_to(page: str):
    if page in PAGES:
        st.session_state[k("page")] = page

def nav_pills():
    cols = st.columns(len(PAGES))
    for i, name in enumerate(PAGES):
        active = st.session_state[k("page")] == name
        with cols[i]:
            st.button(("● " if active else "○ ") + name, key=k(f"nav_{name}"),
                      use_container_width=True, on_click=nav_to, args=(name,))

# -------------------------------
# Hero Section (Top)
# -------------------------------
def hero():
    with st.container():
        st.markdown(
            """
            <div class="amr-hero">
              <div style="display:flex; align-items:flex-start; gap:18px; flex-wrap:wrap;">
                <div style="font-size:48px;">🌊</div>
                <div>
                  <div style="font-size: 2.1rem; font-weight: 700; letter-spacing:.2px;">
                    Almighty Marina Rose
                  </div>
                  <div class="amr-tagline">
                    Full-Stack Developer • Data Scientist • AI for Agriculture
                  </div>
                  <div style="margin-top:10px;">
                    <span class="amr-pill">Fast Portfolio Demos</span>
                    <span class="amr-pill">Predictive Web Apps</span>
                    <span class="amr-pill">Offline-First Concepts</span>
                    <span class="amr-pill">Clean UI/UX</span>
                  </div>
                </div>
              </div>
            </div>
            """, unsafe_allow_html=True
        )
        st.write("")

        cta1, cta2, cta3 = st.columns([1.15, 1.15, 1])
        with cta1:
            if st.button("🚀 View Projects", key=k("cta_projects"), use_container_width=True):
                nav_to("Projects")
        with cta2:
            if st.button("🧰 Services & Pricing", key=k("cta_services"), use_container_width=True):
                nav_to("Services")
        with cta3:
            if st.button("✉️ Contact Me", key=k("cta_contact"), use_container_width=True):
                nav_to("Contact")

# -------------------------------
# Components
# -------------------------------
def section_title(emoji: str, title: str, subtitle: str | None = None):
    st.markdown(f"### {emoji} {title}")
    if subtitle:
        st.markdown(f'<div class="amr-subtle">{subtitle}</div>', unsafe_allow_html=True)
    st.write("")

def project_card(project: Dict[str, Any]):
    with st.container():
        with st.container():
            st.markdown('<div class="amr-card">', unsafe_allow_html=True)
            title = project.get("title", "Untitled")
            subtitle = project.get("subtitle", "")
            summary = project.get("summary", "")
            badges: List[str] = project.get("badges", [])
            links: Dict[str, str] = project.get("links", {})

            st.markdown(f"**{title}**")
            if subtitle:
                st.markdown(f'<div class="amr-subtle">{subtitle}</div>', unsafe_allow_html=True)
            if badges:
                st.write(" ".join([f'<span class="amr-badge">{b}</span>' for b in badges]), unsafe_allow_html=True)
            if summary:
                st.write(summary)

            # Links row
            if links:
                cols = st.columns(len(links))
                for i, (label, url) in enumerate(links.items()):
                    with cols[i]:
                        st.markdown(f"[{label}]({url})")

            st.markdown("</div>", unsafe_allow_html=True)

def services_grid():
    cards = [
        {
            "title": "Website Development",
            "desc": "Modern, responsive sites with clean UI/UX and fast deploy.",
            "price": "₦150k–₦450k (or) $150–$500",
            "bullets": ["Landing pages", "Business sites", "Portfolio demos"]
        },
        {
            "title": "Predictive AI Apps",
            "desc": "ML-powered tools: forecasting, classification, dashboards.",
            "price": "₦250k–₦1.2m (or) $250–$1,200",
            "bullets": ["Data pipelines", "Model training", "Streamlit frontends"]
        },
        {
            "title": "AI Call Assistant",
            "desc": "Reduce missed calls; intent detection; CRM notes.",
            "price": "Custom (scope-based)",
            "bullets": ["Speech-to-text", "Call routing", "Auto-followups"]
        },
        {
            "title": "Maintenance & Support",
            "desc": "Retainers to keep your app updated, secure, and fast.",
            "price": "₦40k–₦120k / mo",
            "bullets": ["Fixes & updates", "Uptime checks", "New features"]
        },
    ]

    cols = st.columns(2)
    for i, c in enumerate(cards):
        with cols[i % 2]:
            st.markdown('<div class="amr-card">', unsafe_allow_html=True)
            st.markdown(f"**{c['title']}**")
            st.markdown(f'<div class="amr-subtle">{c["desc"]}</div>', unsafe_allow_html=True)
            st.write("")
            for b in c["bullets"]:
                st.write(f"• {b}")
            st.write("")
            st.markdown(f"**{c['price']}**")
            st.markdown("</div>", unsafe_allow_html=True)

def skills_matrix():
    left, right = st.columns(2)
    with left:
        st.markdown('<div class="amr-card">', unsafe_allow_html=True)
        st.write("**Core Stack**")
        st.write("• Python, Streamlit, FastAPI")
        st.write("• Pandas, NumPy, scikit-learn")
        st.write("• HTML/CSS, basic JS")
        st.write("• Git, CI basics")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="amr-card">', unsafe_allow_html=True)
        st.write("**Data & AI**")
        st.write("• EDA, feature engineering")
        st.write("• Supervised ML (classification/regression)")
        st.write("• Simple NLP workflows")
        st.write("• Deployment to Streamlit Cloud / servers")
        st.markdown("</div>", unsafe_allow_html=True)

    with right:
        st.markdown('<div class="amr-card">', unsafe_allow_html=True)
        st.write("**Design & UX**")
        st.write("• Layout grids, visual hierarchy")
        st.write("• Accessible color contrast")
        st.write("• Card-based components")
        st.write("• Microcopy & CTAs")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown('<div class="amr-card">', unsafe_allow_html=True)
        st.write("**Tooling**")
        st.write("• Anaconda/JupyterLab")
        st.write("• VS Code / PyCharm")
        st.write("• Basic Docker concepts")
        st.write("• Linux basics")
        st.markdown("</div>", unsafe_allow_html=True)

def testimonials():
    cards = [
        ("“Crisp UI, fast delivery, and clear communication. Would hire again.”", "— Product Owner, SME Retail"),
        ("“Our missed calls dropped dramatically. The call assistant saves us daily.”", "— Ops Lead, Services Company"),
        ("“Smart Farm AI demo convinced our team to pilot sensors.”", "— Agritech NGO")
    ]
    cols = st.columns(3)
    for i, (q, who) in enumerate(cards):
        with cols[i]:
            st.markdown('<div class="amr-card">', unsafe_allow_html=True)
            st.write(q)
            st.markdown(f'<div class="amr-subtle">{who}</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

def contact_form():
    st.markdown('<div class="amr-card">', unsafe_allow_html=True)
    name = st.text_input("Your Name", key=k("c_name"))
    email = st.text_input("Email or WhatsApp", key=k("c_email"))
    about = st.text_area("Tell me about your project / idea", key=k("c_msg"), height=160)
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("✉️ Send Message", key=k("c_send"), use_container_width=True):
            if not name.strip() or not about.strip():
                st.error("Please enter your name and a short message.")
            else:
                messages: List[Dict[str, Any]] = _load_json(MESSAGES_FILE, [])
                payload = {
                    "name": name.strip(),
                    "contact": email.strip(),
                    "message": about.strip(),
                    "timestamp": dt.datetime.now().isoformat(timespec="seconds")
                }
                messages.append(payload)
                if _save_json(MESSAGES_FILE, messages):
                    st.success("Message sent! I’ll get back to you soon.")
    with col2:
        # Download short CV
        cv_text = f"""Almighty Marina Rose — Profile
Role: Full-Stack Developer • Data Scientist
Focus: Fast web apps, predictive AI, clean UI/UX
Highlights:
- Built 'Smart Farm AI' (50+ features) in Streamlit
- Offline-first concepts for rural businesses
- AI Call Assistant for SMEs
Tech: Python, Streamlit, FastAPI, scikit-learn, HTML/CSS
Contact: {email or 'your@email.com'}
"""
        st.download_button(
            "📄 Download Short CV",
            data=cv_text.encode("utf-8"),
            file_name="Almighty_Marina_Rose_CV.txt",
            mime="text/plain",
            key=k("cv_dl"),
            use_container_width=True
        )
    st.markdown("</div>", unsafe_allow_html=True)

def admin_add_project():
    st.markdown('<div class="amr-card">', unsafe_allow_html=True)
    st.write("**Add a new project** (saved locally under `./data/projects.json`)")
    title = st.text_input("Project Title", key=k("p_title"))
    subtitle = st.text_input("Subtitle", key=k("p_subtitle"))
    badges = st.text_input("Badges (comma-separated)", value="Python, Streamlit", key=k("p_badges"))
    summary = st.text_area("Short Summary", key=k("p_summary"))
    link1_label = st.text_input("Link 1 Label", value="Live Demo", key=k("p_l1"))
    link1_url = st.text_input("Link 1 URL", value="#", key=k("p_u1"))
    link2_label = st.text_input("Link 2 Label", value="Code", key=k("p_l2"))
    link2_url = st.text_input("Link 2 URL", value="#", key=k("p_u2"))

    if st.button("➕ Add Project", key=k("p_add"), use_container_width=True):
        if not title.strip():
            st.error("Please provide a project title.")
        else:
            projects = _load_json(PROJECTS_FILE, [])
            entry = {
                "title": title.strip(),
                "subtitle": subtitle.strip(),
                "badges": [b.strip() for b in badges.split(",") if b.strip()],
                "summary": summary.strip(),
                "links": {link1_label.strip(): link1_url.strip()} if link1_label.strip() else {}
            }
            if link2_label.strip():
                entry["links"][link2_label.strip()] = link2_url.strip()
            projects.append(entry)
            if _save_json(PROJECTS_FILE, projects):
                st.success("Project added.")
                st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

# -------------------------------
# Page Renderers
# -------------------------------
def page_home():
    hero()
    st.write("")
    section_title("✨", "Why Work With Me", "Fast iteration, clear communication, and clean design.")
    cols = st.columns(3)
    features = [
        ("⚡ Speed", "Prototype to demo in hours or days, not weeks."),
        ("🎯 Clarity", "Simple UX flows your clients can understand."),
        ("🧠 Applied AI", "Practical ML where it adds real value.")
    ]
    for i, (h, p) in enumerate(features):
        with cols[i]:
            st.markdown('<div class="amr-card">', unsafe_allow_html=True)
            st.write(f"**{h}**")
            st.markdown(f'<div class="amr-subtle">{p}</div>', unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

def page_projects():
    section_title("🧩", "Projects", "Selected builds & demos")
    projects = _load_json(PROJECTS_FILE, [])
    if not projects:
        st.info("No projects yet. Add some in **Admin (Add Project)**.")
        return
    # grid
    cols = st.columns(3)
    for i, p in enumerate(projects):
        with cols[i % 3]:
            project_card(p)

def page_services():
    section_title("🧰", "Services & Pricing", "Transparent ranges — final quote depends on scope")
    services_grid()

def page_skills():
    section_title("🧪", "Skills & Tech Stack", "Grounded in Python + practical AI")
    skills_matrix()

def page_testimonials():
    section_title("💬", "Testimonials", "What clients and partners say")
    testimonials()

def page_contact():
    section_title("✉️", "Contact", "Tell me about your project. Replies typically same day.")
    contact_form()

def page_admin():
    section_title("🛠️", "Admin — Add Project", "Local-only helper to grow your portfolio list")
    admin_add_project()

# -------------------------------
# Layout & Routing
# -------------------------------
nav_pills()
st.write("")  # spacing
page = st.session_state[k("page")]

if page == "Home":
    page_home()
elif page == "Projects":
    page_projects()
elif page == "Services":
    page_services()
elif page == "Skills":
    page_skills()
elif page == "Testimonials":
    page_testimonials()
elif page == "Contact":
    page_contact()
elif page == "Admin (Add Project)":
    page_admin()

# -------------------------------
# Footer
# -------------------------------
st.write("")
st.write("")
st.markdown("---")
footer_cols = st.columns([1.2, 1, 1])
with footer_cols[0]:
    st.markdown("**Almighty Marina Rose**")
    st.markdown('<div class="amr-subtle">Developer • Data Scientist • AI for Agriculture</div>', unsafe_allow_html=True)
with footer_cols[1]:
    st.markdown("**Quick Links**")
    st.markdown("- Home\n- Projects\n- Services\n- Contact")
with footer_cols[2]:
    st.markdown("**Get in touch**")
    st.markdown("• WhatsApp / Email (add in Contact)")
    st.markdown("• Based in USA • Remote-friendly")
