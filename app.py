"""
app.py — Arwin's Personal Portfolio Website (Single-Page Streamlit App)
=======================================================================
Run locally:
    streamlit run app.py

Edit your content, projects, photos/videos, and contact form in:
    projects_data.py
"""

import base64
import html
import mimetypes
import re
from pathlib import Path

import requests
import streamlit as st
import streamlit.components.v1 as components

from pixelfx_canvas import PIXELFX_HERO_HTML
from projects_data import FORMSPREE_ENDPOINT, KEYCAP_GALLERY, PROFILE, PROJECTS, SURVEY_TOPICS
from styles import CUSTOM_CSS

BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_title=f"{PROFILE['name']} | Portfolio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Inject bold layered deep-blue + orange design system
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# =====================================================================
# HELPERS
# =====================================================================
def render_html(markup: str) -> None:
    """Render raw HTML safely without Markdown turning indented lines into code blocks."""
    compact = " ".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(compact, unsafe_allow_html=True)


def media_to_data_uri(rel_path: str) -> str:
    """Convert a local image file to a base64 data URI for HTML cards."""
    full_path = BASE_DIR / rel_path
    if not full_path.exists():
        return ""
    mime_type, _ = mimetypes.guess_type(str(full_path))
    if full_path.suffix.lower() == ".svg":
        mime_type = "image/svg+xml"
    mime_type = mime_type or "image/png"
    encoded = base64.b64encode(full_path.read_bytes()).decode("ascii")
    return f"data:{mime_type};base64,{encoded}"


def render_media(rel_path: str, media_type: str = "image", caption: str = "") -> None:
    """Display either a photo (SVG/PNG/JPG/WEBP) or a video (MP4/WEBM/MOV)."""
    full_path = BASE_DIR / rel_path
    if not full_path.exists():
        st.warning(f"Media file not found: `{rel_path}`. Add the file to your `images/` folder.")
        return

    ext = full_path.suffix.lower()
    if media_type == "video" or ext in {".mp4", ".webm", ".mov"}:
        st.video(str(full_path))
        if caption:
            st.caption(caption)
    elif ext == ".svg":
        data_uri = media_to_data_uri(rel_path)
        alt_text = html.escape(caption or "Project preview")
        render_html(
            f'<img src="{data_uri}" alt="{alt_text}" '
            f'style="width:100%; border-radius:14px; border:3px solid #3B5FCC; display:block;" />'
        )
    else:
        st.image(str(full_path), caption=caption or None, use_container_width=True)


def is_valid_contact(value: str) -> bool:
    """Accept either a valid email address or a phone number (7+ digits)."""
    value = value.strip()
    email_ok = bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", value))
    digits = re.sub(r"\D", "", value)
    phone_ok = 7 <= len(digits) <= 15 and bool(re.match(r"^[\d\s\-\(\)\+\.]+$", value))
    return email_ok or phone_ok


def render_navbar(in_detail_view: bool = False) -> None:
    """Render the simplistic top navigation bar."""
    if in_detail_view:
        links_html = (
            '<a class="nav-link active" href="?" target="_self">← Back to Portfolio</a>'
        )
    else:
        links_html = (
            '<a class="nav-link active" href="#home">Home</a>'
            '<a class="nav-link" href="#projects">About &amp; Projects</a>'
            '<a class="nav-link" href="#contact">Contact &amp; Survey</a>'
        )
    render_html(
        f"""
        <nav class="top-nav" aria-label="Main navigation">
            <a class="nav-brand" href="?" target="_self">
                <span class="nav-brand-dot"></span>{html.escape(PROFILE["name"])}
            </a>
            <div class="nav-links">{links_html}</div>
        </nav>
        """
    )


def render_footer() -> None:
    """Render a bold, simple site footer."""
    social = PROFILE["social"]
    render_html(
        f"""
        <footer class="site-footer">
            <div><strong>{html.escape(PROFILE["name"])}</strong> — Arduino · 3D Printing · Keycaps · Code &amp; Game Design</div>
            <div>{html.escape(social["email_display"])}</div>
        </footer>
        """
    )


# =====================================================================
# FULL-SCREEN PROJECT DETAIL VIEW (When a user clicks one of the 3 panels)
# =====================================================================
def render_project_detail(project: dict) -> None:
    tools_html = "".join(f'<span class="skill-chip-orange">{html.escape(t)}</span>' for t in project["tools"])
    render_html(
        f"""
        <div class="hero-box" style="padding:2rem 2.25rem;">
            <div class="hero-kicker">{html.escape(project["category"])}</div>
            <h1 class="hero-title" style="font-size:clamp(1.9rem,4vw,2.9rem) !important;">
                {html.escape(project["title"])}
            </h1>
            <div style="margin-top:0.75rem;">{tools_html}</div>
        </div>
        """
    )

    left, right = st.columns([1.25, 1], gap="large")
    with left:
        render_media(project["media"], project.get("media_type", "image"), caption=project["title"])

    with right:
        render_html(
            f"""
            <div class="card-detail">
                <h3 style="margin-top:0;">About This Project</h3>
                <p style="line-height:1.65; color:#1E293B; margin-bottom:0;">
                    {html.escape(project["full_description"])}
                </p>
            </div>
            <div class="card-learned">
                <h3 style="margin-top:0;">What I Learned</h3>
                <p style="line-height:1.65; color:#1E293B; margin-bottom:0;">
                    {html.escape(project["what_i_learned"])}
                </p>
            </div>
            """
        )

    if project.get("has_gallery"):
        render_html(
            '<div class="section-heading" style="margin-top:2rem;">Keycap Designs Gallery</div>'
            '<div class="section-bar"></div>'
        )
        cols = st.columns(3, gap="medium")
        for idx, item in enumerate(KEYCAP_GALLERY):
            with cols[idx % 3]:
                render_media(item["media"], item.get("media_type", "image"), caption=item["name"])
                render_html(
                    f"""
                    <div class="card-gallery">
                        <strong style="color:#0F172A; font-size:1.05rem;">{html.escape(item["name"])}</strong>
                        <p style="margin:0.35rem 0 0 0; color:#1E293B; font-size:0.92rem;">
                            {html.escape(item["notes"])}
                        </p>
                    </div>
                    """
                )


# =====================================================================
# MAIN SINGLE-PAGE PORTFOLIO
# (Home + PixelFX -> About & 3 Expanding Project Panels -> Contact Info & Survey)
# =====================================================================
def render_single_page() -> None:
    # --- SECTION 1: HOME HERO ---
    render_html(
        f"""
        <div id="home"></div>
        <section class="hero-box">
            <div class="hero-kicker">{html.escape(PROFILE["headline"])}</div>
            <h1 class="hero-title">Hi, I'm {html.escape(PROFILE["name"])}.</h1>
            <p class="hero-subtitle">{html.escape(PROFILE["tagline"])}</p>
            <div class="hero-actions">
                <a class="btn-orange" href="#projects">View My Work ↓</a>
                <a class="btn-outline-light" href="#contact">Contact &amp; Survey ↓</a>
            </div>
        </section>
        """
    )

    # Interactive PixelFX visual canvas (game design nod)
    components.html(PIXELFX_HERO_HTML, height=160, scrolling=False)

    # --- SECTION 2: ABOUT & PROJECTS COMBINED ---
    render_html(
        '<div id="projects" style="padding-top:1.75rem;"></div>'
        '<div class="section-heading">About Me &amp; My Projects</div>'
        '<div class="section-bar"></div>'
    )

    skills_html = ""
    for idx, (group_name, items) in enumerate(PROFILE["skills"].items()):
        chip_class = "skill-chip" if idx == 0 else "skill-chip-orange"
        chips = "".join(f'<span class="{chip_class}">{html.escape(s)}</span>' for s in items)
        skills_html += (
            f'<div style="margin-top:0.65rem;">'
            f'<strong style="color:#1E3A8A; display:block; margin-bottom:0.25rem;">{html.escape(group_name)}</strong>'
            f'{chips}</div>'
        )

    render_html(
        f"""
        <div class="card-about">
            <p style="font-size:1.05rem; line-height:1.65; margin:0 0 0.75rem 0; color:#0F172A;">
                {html.escape(PROFILE["bio"])}
            </p>
            {skills_html}
        </div>
        """
    )

    render_html(
        '<p style="font-weight:700; color:#1E3A8A; margin:0.5rem 0 0.25rem 0;">'
        'Hover over any panel to preview — click to open the full project:</p>'
    )

    # 3 Large Hover-to-Expand Project Panels covering most of the screen
    cards_html = []
    for idx, proj in enumerate(PROJECTS, start=1):
        img_uri = media_to_data_uri(proj["media"]) if proj.get("media_type", "image") == "image" else ""
        if img_uri:
            preview_tag = (
                f'<img class="expand-preview-img" src="{img_uri}" '
                f'alt="{html.escape(proj["title"])}" />'
            )
        else:
            preview_tag = (
                '<div class="expand-preview-img" style="display:flex;align-items:center;'
                'justify-content:center;font-weight:700;color:#FDBA74;">'
                '▶ Video Preview — Click to Watch</div>'
            )

        tools_html = "".join(f'<span class="tool-pill">{html.escape(t)}</span>' for t in proj["tools"])
        cards_html.append(
            f'<a class="expand-card expand-card-{idx}" href="?project={html.escape(proj["id"])}" target="_self">'
            f'<div>'
            f'<div class="expand-top">'
            f'<span class="expand-num">{html.escape(proj["number"])}</span>'
            f'<span class="expand-cat">{html.escape(proj["category"])}</span>'
            f'</div>'
            f'{preview_tag}'
            f'<h2 class="expand-title">{html.escape(proj["title"])}</h2>'
            f'<p class="expand-desc">{html.escape(proj["short_description"])}</p>'
            f'<div class="expand-tools">{tools_html}</div>'
            f'</div>'
            f'<div class="expand-cta">Open Project →</div>'
            f'</a>'
        )

    render_html(f'<div class="expand-grid">{"".join(cards_html)}</div>')

    # --- SECTION 3: CONTACT INFO & SURVEY ---
    render_html(
        '<div id="contact" style="padding-top:1.75rem;"></div>'
        '<div class="section-heading">Contact Info &amp; Survey</div>'
        '<div class="section-bar"></div>'
    )

    social = PROFILE["social"]
    info_col, form_col = st.columns([1, 1.6], gap="large")

    with info_col:
        render_html(
            f"""
            <div class="card-contact">
                <h3 style="margin-top:0;">Contact Info</h3>
                <p style="color:#1E293B; line-height:1.6; margin-bottom:1rem;">
                    Recruiter, client, or interested in custom keycaps? Reach out directly or fill out the quick survey.
                </p>
                <p style="margin:0 0 0.65rem 0; color:#1E293B;">
                    <strong style="color:#1E3A8A;">Email:</strong><br>{html.escape(social["email_display"])}
                </p>
                <p style="margin:0 0 0.65rem 0; color:#1E293B;">
                    <strong style="color:#1E3A8A;">Phone:</strong><br>{html.escape(social["phone_display"])}
                </p>
                <p style="margin:0 0 0.65rem 0; color:#1E293B;">
                    <strong style="color:#1E3A8A;">GitHub:</strong><br>
                    <a href="{html.escape(social["github"])}" target="_blank" style="color:#0F172A; text-decoration:underline; font-weight:600;">
                        {html.escape(social["github"])}
                    </a>
                </p>
                <p style="margin:0; color:#1E293B;">
                    <strong style="color:#1E3A8A;">LinkedIn:</strong><br>{html.escape(social["linkedin"])}
                </p>
            </div>
            """
        )

    with form_col:
        with st.form("contact_survey", clear_on_submit=False):
            full_name = st.text_input(
                "Full Name *",
                placeholder="e.g., Alex Rivera",
            )
            contact_info = st.text_input(
                "Email or Phone Number *",
                placeholder="e.g., alex@example.com or (555) 123-4567",
            )
            topic = st.selectbox(
                "What are you reaching out about? *",
                options=SURVEY_TOPICS,
            )
            message = st.text_area(
                "Short Message *",
                placeholder="Tell me about the role, project, or keycap order...",
                height=130,
            )
            submitted = st.form_submit_button("Submit Survey →")

        if submitted:
            errors = []
            if not full_name.strip():
                errors.append("Please enter your **Full Name**.")
            if not contact_info.strip():
                errors.append("Please enter your **Email or Phone Number**.")
            elif not is_valid_contact(contact_info):
                errors.append("Please enter a valid **email address** or **phone number**.")
            if not message.strip():
                errors.append("Please enter a **short message**.")

            if errors:
                for err in errors:
                    st.error(err)
            elif "YOUR_FORM_ID" in FORMSPREE_ENDPOINT:
                st.warning(
                    "Your survey is ready, but not connected to your email yet! "
                    "Update `FORMSPREE_ENDPOINT` in `projects_data.py` with your free Formspree URL."
                )
            else:
                try:
                    resp = requests.post(
                        FORMSPREE_ENDPOINT,
                        data={
                            "full_name": full_name.strip(),
                            "contact": contact_info.strip(),
                            "topic": topic,
                            "message": message.strip(),
                        },
                        headers={"Accept": "application/json"},
                        timeout=10,
                    )
                    if resp.ok:
                        st.success("Thanks for submitting the survey! Your message was sent to Arwin.")
                    else:
                        st.error(
                            "Something went wrong sending your message. "
                            "Please double-check your Formspree endpoint or try again in a moment."
                        )
                except requests.RequestException:
                    st.error("Network error: could not reach the form service. Please try again.")


# =====================================================================
# ROUTER (Single page by default; opens project detail when clicked)
# =====================================================================
selected_project_id = st.query_params.get("project", None)
selected_project = (
    next((p for p in PROJECTS if p["id"] == selected_project_id), None)
    if selected_project_id
    else None
)

render_navbar(in_detail_view=bool(selected_project))

if selected_project:
    render_project_detail(selected_project)
else:
    render_single_page()

render_footer()
