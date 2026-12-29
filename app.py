"""
app.py — Arwin's Personal Portfolio Website (Streamlit)
=======================================================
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
from projects_data import FORMSPREE_ENDPOINT, KEYCAP_GALLERY, PROFILE, PROJECTS, RESUME
from styles import CUSTOM_CSS

BASE_DIR = Path(__file__).parent

st.set_page_config(
    page_title=f"{PROFILE['name']} | Portfolio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Inject bold 60-30-10 design system
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


# =====================================================================
# HELPERS
# =====================================================================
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
        st.markdown(
            f'<img src="{data_uri}" alt="{alt_text}" '
            f'style="width:100%; border-radius:14px; border:3px solid #1E3A8A; display:block;" />',
            unsafe_allow_html=True,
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


def render_navbar(active_page: str) -> None:
    """Render the simplistic top navigation bar."""
    nav_items = [
        ("home", "Home"),
        ("work", "About & Projects"),
        ("contact", "Contact"),
    ]
    links_html = "".join(
        f'<a class="nav-link {"active" if active_page == key else ""}" '
        f'href="?page={key}" target="_self">{label}</a>'
        for key, label in nav_items
    )
    st.markdown(
        f"""
        <nav class="top-nav" aria-label="Main navigation">
            <a class="nav-brand" href="?page=home" target="_self">
                <span class="nav-brand-dot"></span>{html.escape(PROFILE["name"])}
            </a>
            <div class="nav-links">{links_html}</div>
        </nav>
        """,
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    """Render a bold, simple site footer."""
    social = PROFILE["social"]
    st.markdown(
        f"""
        <footer class="site-footer">
            <div><strong>{html.escape(PROFILE["name"])}</strong> — Arduino · 3D Printing · Keycaps · Code &amp; Game Design</div>
            <div>{html.escape(social["email_display"])}</div>
        </footer>
        """,
        unsafe_allow_html=True,
    )


# =====================================================================
# PAGE 1: HOME (Hero + PixelFX + Highlights + Resume Summary & PDF)
# =====================================================================
def render_home() -> None:
    st.markdown(
        f"""
        <section class="hero-box">
            <div class="hero-kicker">{html.escape(PROFILE["headline"])}</div>
            <h1 class="hero-title">Hi, I'm {html.escape(PROFILE["name"])}.</h1>
            <p class="hero-subtitle">{html.escape(PROFILE["tagline"])}</p>
            <div class="hero-actions">
                <a class="btn-orange" href="?page=work" target="_self">View My Work →</a>
                <a class="btn-outline-light" href="?page=contact" target="_self">Contact Me</a>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    # Interactive PixelFX visual canvas (nod to game design)
    components.html(PIXELFX_HERO_HTML, height=160, scrolling=False)

    # 3 Bold Focus Pillars
    st.markdown('<div class="section-heading">What I Build</div><div class="section-bar"></div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3, gap="medium")
    pillars = [
        ("Arduino & 3D Printing", "Custom physical builds combining microcontrollers, electronics, and 3D-printed parts."),
        ("Custom Keycap Business", "Original keycap designs modeled and 3D-printed from scratch and sold to friends."),
        ("Code & Game Design", "Programming in Python, Java, and JavaScript with a strong interest in game design."),
    ]
    for col, (title, desc) in zip((col1, col2, col3), pillars):
        with col:
            st.markdown(
                f"""
                <div class="solid-card">
                    <h3 style="margin-top:0; margin-bottom:0.5rem;">{html.escape(title)}</h3>
                    <p style="margin:0; color:#334155; line-height:1.55;">{html.escape(desc)}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    # Resume Summary + PDF Download
    st.markdown('<div class="section-heading" style="margin-top:1.5rem;">Resume</div><div class="section-bar"></div>', unsafe_allow_html=True)
    r_col1, r_col2 = st.columns([2, 1], gap="large")

    with r_col1:
        edu_html = "".join(
            f"<p style='margin:0 0 0.75rem 0;'><strong>{html.escape(e['title'])}</strong> "
            f"<span style='color:#475569;'>({html.escape(e['dates'])})</span><br>"
            f"<span style='color:#334155;'>{html.escape(e['details'])}</span></p>"
            for e in RESUME["education"]
        )
        exp_html = "".join(
            f"<p style='margin:0 0 0.75rem 0;'><strong>{html.escape(e['role'])}</strong> "
            f"<span style='color:#475569;'>({html.escape(e['dates'])})</span><br>"
            f"<span style='color:#334155;'>{html.escape(e['details'])}</span></p>"
            for e in RESUME["experience"]
        )
        st.markdown(
            f"""
            <div class="solid-card">
                <h3 style="margin-top:0;">Education</h3>
                {edu_html}
                <h3 style="margin-top:1.25rem;">Experience &amp; Highlights</h3>
                {exp_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

    with r_col2:
        st.markdown(
            """
            <div class="solid-card-blue">
                <h3 style="color:#F7F9FC !important; margin-top:0;">Download PDF</h3>
                <p style="color:#E2E8F0; line-height:1.55; margin-bottom:0.5rem;">
                    Grab a clean PDF copy of my resume for your records.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        pdf_file = BASE_DIR / RESUME["pdf_path"]
        if pdf_file.exists():
            st.download_button(
                label="Download Resume (PDF)",
                data=pdf_file.read_bytes(),
                file_name=pdf_file.name,
                mime="application/pdf",
                use_container_width=True,
            )
        else:
            st.info(
                f"Resume PDF placeholder: add your PDF at `{RESUME['pdf_path']}` "
                "and the download button will automatically activate here."
            )


# =====================================================================
# PAGE 2: ABOUT & PROJECTS COMBINED
# (Bio + 3 Large Hover-to-Expand Project Buttons -> Full Project View)
# =====================================================================
def render_work(selected_project_id: str | None) -> None:
    if selected_project_id:
        project = next((p for p in PROJECTS if p["id"] == selected_project_id), None)
        if project:
            render_project_detail(project)
            return

    # Combined About + Skills Banner
    st.markdown('<div class="section-heading">About Me &amp; My Projects</div><div class="section-bar"></div>', unsafe_allow_html=True)

    skills_html = ""
    for idx, (group_name, items) in enumerate(PROFILE["skills"].items()):
        chip_class = "skill-chip" if idx == 0 else "skill-chip-orange"
        chips = "".join(f'<span class="{chip_class}">{html.escape(s)}</span>' for s in items)
        skills_html += (
            f'<div style="margin-top:0.65rem;">'
            f'<strong style="color:#1E3A8A; display:block; margin-bottom:0.25rem;">{html.escape(group_name)}</strong>'
            f'{chips}</div>'
        )

    st.markdown(
        f"""
        <div class="solid-card">
            <p style="font-size:1.05rem; line-height:1.65; margin:0 0 0.75rem 0; color:#0F172A;">
                {html.escape(PROFILE["bio"])}
            </p>
            {skills_html}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Instruction line for the 3 expanding project buttons
    st.markdown(
        '<p style="font-weight:700; color:#1E3A8A; margin:0.5rem 0 0.25rem 0;">'
        'Hover over any panel to preview — click to open the full project:</p>',
        unsafe_allow_html=True,
    )

    # 3 Large Hover-to-Expand Project Panels covering most of the screen
    cards_html = []
    for proj in PROJECTS:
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
            f"""
            <a class="expand-card" href="?page=work&project={html.escape(proj['id'])}" target="_self">
                <div>
                    <div class="expand-top">
                        <span class="expand-num">{html.escape(proj['number'])}</span>
                        <span class="expand-cat">{html.escape(proj['category'])}</span>
                    </div>
                    {preview_tag}
                    <h2 class="expand-title">{html.escape(proj['title'])}</h2>
                    <p class="expand-desc">{html.escape(proj['short_description'])}</p>
                    <div class="expand-tools">{tools_html}</div>
                </div>
                <div class="expand-cta">Open Project →</div>
            </a>
            """
        )

    st.markdown(f'<div class="expand-grid">{"".join(cards_html)}</div>', unsafe_allow_html=True)


def render_project_detail(project: dict) -> None:
    """Full-screen detail view when a user clicks one of the 3 expanding panels."""
    st.markdown(
        '<a class="btn-orange" href="?page=work" target="_self" style="margin-bottom:1.25rem;">'
        '← Back to All Projects</a>',
        unsafe_allow_html=True,
    )

    tools_html = "".join(f'<span class="skill-chip-orange">{html.escape(t)}</span>' for t in project["tools"])
    st.markdown(
        f"""
        <div class="hero-box" style="padding:2rem 2.25rem; margin-top:1rem;">
            <div class="hero-kicker">{html.escape(project["category"])}</div>
            <h1 class="hero-title" style="font-size:clamp(1.9rem,4vw,2.9rem) !important;">
                {html.escape(project["title"])}
            </h1>
            <div style="margin-top:0.75rem;">{tools_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.25, 1], gap="large")
    with left:
        render_media(project["media"], project.get("media_type", "image"), caption=project["title"])

    with right:
        st.markdown(
            f"""
            <div class="solid-card">
                <h3 style="margin-top:0;">About This Project</h3>
                <p style="line-height:1.65; color:#0F172A; margin-bottom:0;">
                    {html.escape(project["full_description"])}
                </p>
            </div>
            <div class="solid-card-blue">
                <h3 style="color:#F7F9FC !important; margin-top:0;">What I Learned</h3>
                <p style="line-height:1.65; color:#E2E8F0; margin-bottom:0;">
                    {html.escape(project["what_i_learned"])}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Keycap Designs Gallery (shown on the Keycap Business project)
    if project.get("has_gallery"):
        st.markdown(
            '<div class="section-heading" style="margin-top:2rem;">Keycap Designs Gallery</div>'
            '<div class="section-bar"></div>',
            unsafe_allow_html=True,
        )
        cols = st.columns(3, gap="medium")
        for idx, item in enumerate(KEYCAP_GALLERY):
            with cols[idx % 3]:
                render_media(item["media"], item.get("media_type", "image"), caption=item["name"])
                st.markdown(
                    f"""
                    <div class="solid-card" style="margin-top:0.6rem; padding:1rem 1.2rem;">
                        <strong style="color:#1E3A8A; font-size:1.05rem;">{html.escape(item['name'])}</strong>
                        <p style="margin:0.35rem 0 0 0; color:#334155; font-size:0.92rem;">
                            {html.escape(item['notes'])}
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


# =====================================================================
# PAGE 3: CONTACT (Simplistic Survey -> Emails Arwin via Formspree)
# =====================================================================
def render_contact() -> None:
    st.markdown('<div class="section-heading">Contact Me</div><div class="section-bar"></div>', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="solid-card-blue">
            <h3 style="color:#F7F9FC !important; margin-top:0;">Get in Touch</h3>
            <p style="color:#E2E8F0; margin:0; line-height:1.6;">
                Recruiter, client, or interested in custom keycaps? Fill out this quick form with your
                full name and either your email or phone number — it goes straight to my inbox.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("contact_survey", clear_on_submit=False):
        full_name = st.text_input(
            "Full Name *",
            placeholder="e.g., Alex Rivera",
        )
        contact_info = st.text_input(
            "Email or Phone Number *",
            placeholder="e.g., alex@example.com or (555) 123-4567",
        )
        message = st.text_area(
            "Short Message *",
            placeholder="Tell me about the role, project, or keycap order...",
            height=140,
        )
        submitted = st.form_submit_button("Send Message →")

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
                "Your form is ready, but not connected to your email yet! "
                "Update `FORMSPREE_ENDPOINT` in `projects_data.py` with your free Formspree URL."
            )
        else:
            try:
                resp = requests.post(
                    FORMSPREE_ENDPOINT,
                    data={
                        "full_name": full_name.strip(),
                        "contact": contact_info.strip(),
                        "message": message.strip(),
                    },
                    headers={"Accept": "application/json"},
                    timeout=10,
                )
                if resp.ok:
                    st.success("Thanks for reaching out! Your message was sent to Arwin.")
                else:
                    st.error(
                        "Something went wrong sending your message. "
                        "Please double-check your Formspree endpoint or try again in a moment."
                    )
            except requests.RequestException:
                st.error("Network error: could not reach the form service. Please try again.")


# =====================================================================
# ROUTER
# =====================================================================
page = st.query_params.get("page", "home")
if page not in {"home", "work", "contact"}:
    page = "home"

selected_project = st.query_params.get("project", None)

render_navbar(page)

if page == "home":
    render_home()
elif page == "work":
    render_work(selected_project)
elif page == "contact":
    render_contact()

render_footer()
