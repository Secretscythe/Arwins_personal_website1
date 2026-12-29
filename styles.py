"""
styles.py — Bold Deep-Blue Layered Theme for Arwin's Streamlit Portfolio
=========================================================================
Full-page deep blue with subtle, static shade shifts across sections
(no color animations) + bold orange (#F97316) accents with dark text (#0F172A)
and crisp off-white (#F7F9FC) typography.
"""

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&family=Inter:wght@400;500;600;700&display=swap');

:root {
    /* Layered Deep-Blue Palette (subtle static shifts per section) */
    --blue-page: #0F1F4B;       /* Base full-page background */
    --blue-nav: #172B66;        /* Top navigation bar */
    --blue-hero: #1E3A8A;       /* Hero banner (signature deep blue) */
    --blue-pillars: #152A63;    /* "What I Build" cards */
    --blue-resume: #1B347A;     /* Resume summary section */
    --blue-about: #162D6C;      /* About & Skills banner */
    --blue-contact: #183275;    /* Contact section */
    --blue-footer: #0A1536;     /* Deepest navy anchor footer */
    --blue-border: #2E4FA8;     /* Crisp structural border */

    /* High-Contrast Accent & Text */
    --orange: #F97316;
    --orange-hover: #EA580C;
    --text-light: #F7F9FC;
    --text-soft: #DBEAFE;
    --ink: #0F172A;
}

/* Global full-page deep blue & Streamlit chrome cleanup */
html {
    scroll-behavior: smooth;
}

html, body, [data-testid="stAppViewContainer"], .stApp {
    background-color: var(--blue-page) !important;
    color: var(--text-light) !important;
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
}

#MainMenu, footer, [data-testid="stHeader"] {
    visibility: hidden;
    height: 0;
}

.block-container {
    max-width: 1180px !important;
    padding-top: 1.2rem !important;
    padding-bottom: 3rem !important;
    padding-left: 1.5rem !important;
    padding-right: 1.5rem !important;
}

h1, h2, h3, h4, p, label {
    color: var(--text-light) !important;
}

h1, h2, h3, h4 {
    font-family: 'Space Grotesk', sans-serif !important;
    letter-spacing: -0.02em;
}

/* =========================================================
   TOP NAVIGATION BAR (Shade: --blue-nav)
   ========================================================= */
.top-nav {
    display: flex;
    align-items: center;
    justify-content: space-between;
    background-color: var(--blue-nav);
    padding: 0.9rem 1.5rem;
    border-radius: 14px;
    border: 2px solid var(--blue-border);
    margin-bottom: 1.75rem;
    box-shadow: 0 8px 24px rgba(5, 10, 30, 0.35);
    flex-wrap: wrap;
    gap: 0.75rem;
}

.nav-brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.35rem;
    font-weight: 700;
    color: var(--text-light) !important;
    text-decoration: none !important;
    letter-spacing: -0.02em;
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
}

.nav-brand-dot {
    width: 11px;
    height: 11px;
    background-color: var(--orange);
    display: inline-block;
    border-radius: 2px;
}

.nav-links {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
}

.nav-link {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.95rem;
    font-weight: 700;
    padding: 0.55rem 1.1rem;
    border-radius: 8px;
    text-decoration: none !important;
    color: var(--text-light) !important;
    background-color: transparent;
    border: 2px solid transparent;
    transition: transform 0.16s ease, border-color 0.16s ease;
}

.nav-link:hover {
    border-color: var(--orange);
    transform: translateY(-1px);
}

.nav-link.active {
    background-color: var(--orange) !important;
    color: var(--ink) !important;
    border-color: var(--orange) !important;
}

/* =========================================================
   HERO SECTION (Shade: --blue-hero)
   ========================================================= */
.hero-box {
    background-color: var(--blue-hero);
    color: var(--text-light);
    border-radius: 18px;
    padding: 2.75rem 2.5rem;
    margin-bottom: 1.75rem;
    border: 2px solid #3B5FCC;
    border-bottom: 6px solid var(--orange);
    box-shadow: 0 14px 34px rgba(5, 10, 30, 0.4);
}

.hero-kicker {
    display: inline-block;
    background-color: var(--orange);
    color: var(--ink) !important;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 0.8rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    padding: 0.3rem 0.75rem;
    border-radius: 6px;
    margin-bottom: 1rem;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: clamp(2.4rem, 5vw, 3.8rem) !important;
    font-weight: 700 !important;
    color: var(--text-light) !important;
    line-height: 1.08 !important;
    margin: 0 0 0.9rem 0 !important;
}

.hero-subtitle {
    font-size: 1.15rem;
    line-height: 1.6;
    color: var(--text-soft) !important;
    max-width: 680px;
    margin: 0 0 1.75rem 0;
}

.hero-actions {
    display: flex;
    gap: 0.9rem;
    flex-wrap: wrap;
}

/* Bold Orange Primary CTA (Dark text for high contrast) */
.btn-orange {
    display: inline-block;
    background-color: var(--orange) !important;
    color: var(--ink) !important;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 1rem;
    padding: 0.85rem 1.6rem;
    border-radius: 10px;
    text-decoration: none !important;
    border: 2px solid var(--orange);
    transition: transform 0.18s ease, background-color 0.18s ease, box-shadow 0.18s ease;
    cursor: pointer;
}

.btn-orange:hover {
    background-color: var(--orange-hover) !important;
    border-color: var(--orange-hover) !important;
    color: var(--ink) !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 18px rgba(249, 115, 22, 0.45);
}

.btn-outline-light {
    display: inline-block;
    background-color: transparent !important;
    color: var(--text-light) !important;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 1rem;
    padding: 0.85rem 1.5rem;
    border-radius: 10px;
    text-decoration: none !important;
    border: 2px solid var(--text-light);
    transition: transform 0.18s ease, background-color 0.18s ease, color 0.18s ease;
}

.btn-outline-light:hover {
    background-color: var(--text-light) !important;
    color: var(--blue-hero) !important;
    transform: translateY(-2px);
}

/* =========================================================
   SECTION BANDS & CARDS (Static, subtle deep-blue shifts)
   ========================================================= */
.card-pillars {
    background-color: var(--blue-pillars);
    border: 2px solid var(--blue-border);
    border-top: 4px solid var(--orange);
    border-radius: 14px;
    padding: 1.5rem 1.65rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 8px 20px rgba(5, 10, 30, 0.25);
}

.card-resume {
    background-color: var(--blue-resume);
    border: 2px solid #3558BA;
    border-radius: 14px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 8px 22px rgba(5, 10, 30, 0.28);
}

.card-resume-side {
    background-color: #132559;
    border: 2px solid var(--blue-border);
    border-left: 6px solid var(--orange);
    border-radius: 14px;
    padding: 1.5rem 1.65rem;
    margin-bottom: 1.25rem;
}

.card-about {
    background-color: var(--blue-about);
    border: 2px solid var(--blue-border);
    border-left: 6px solid var(--orange);
    border-radius: 14px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 8px 22px rgba(5, 10, 30, 0.28);
}

.card-contact {
    background-color: var(--blue-contact);
    border: 2px solid #3558BA;
    border-left: 6px solid var(--orange);
    border-radius: 14px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 1.4rem;
}

.card-detail {
    background-color: #162B66;
    border: 2px solid var(--blue-border);
    border-radius: 14px;
    padding: 1.5rem 1.75rem;
    margin-bottom: 1.25rem;
}

.card-learned {
    background-color: #1E3A8A;
    border: 2px solid #3B5FCC;
    border-left: 6px solid var(--orange);
    border-radius: 14px;
    padding: 1.5rem 1.75rem;
    margin-bottom: 1.25rem;
}

.card-gallery {
    background-color: #14275E;
    border: 2px solid var(--blue-border);
    border-radius: 12px;
    padding: 1rem 1.2rem;
    margin-top: 0.6rem;
}

/* =========================================================
   THREE LARGE EXPANDING PROJECT BUTTONS / PANELS
   (Subtle static shade variation across Panel 1, 2, 3)
   ========================================================= */
.expand-grid {
    display: flex;
    gap: 1rem;
    width: 100%;
    min-height: 62vh;
    margin: 1.25rem 0 2rem 0;
}

.expand-card {
    position: relative;
    flex: 1 1 0%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    color: var(--text-light) !important;
    text-decoration: none !important;
    border-radius: 18px;
    padding: 1.75rem;
    border: 3px solid var(--blue-border);
    overflow: hidden;
    transition: flex 0.38s cubic-bezier(0.22, 1, 0.36, 1),
                transform 0.25s ease,
                border-color 0.25s ease,
                box-shadow 0.25s ease;
    cursor: pointer;
}

/* Slight static shade difference per panel */
.expand-card-1 { background-color: #162E6E; }
.expand-card-2 { background-color: #1E3A8A; }
.expand-card-3 { background-color: #14285E; }

.expand-grid:hover .expand-card {
    flex: 0.82 1 0%;
}

.expand-grid .expand-card:hover {
    flex: 1.85 1 0%;
    border-color: var(--orange);
    transform: translateY(-4px);
    box-shadow: 0 18px 36px rgba(5, 10, 30, 0.48);
}

.expand-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 1rem;
}

.expand-num {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.1rem;
    font-weight: 700;
    color: var(--ink) !important;
    background-color: var(--orange);
    padding: 0.25rem 0.65rem;
    border-radius: 6px;
}

.expand-cat {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: #FDBA74 !important;
}

.expand-preview-img {
    width: 100%;
    height: 175px;
    object-fit: cover;
    border-radius: 12px;
    border: 2px solid #3B5FCC;
    margin-bottom: 1.1rem;
    background-color: #0D1B42;
    transition: height 0.35s ease, border-color 0.25s ease;
}

.expand-card:hover .expand-preview-img {
    height: 220px;
    border-color: var(--orange);
}

.expand-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.45rem;
    font-weight: 700;
    color: var(--text-light) !important;
    line-height: 1.2;
    margin: 0 0 0.65rem 0;
}

.expand-desc {
    font-size: 0.96rem;
    line-height: 1.55;
    color: var(--text-soft) !important;
    margin: 0 0 1rem 0;
    max-height: 4.7em;
    overflow: hidden;
    transition: max-height 0.35s ease;
}

.expand-card:hover .expand-desc {
    max-height: 12em;
}

.expand-tools {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
    margin-bottom: 1.2rem;
}

.tool-pill {
    font-size: 0.78rem;
    font-weight: 700;
    background-color: #0C1A40;
    color: var(--text-light) !important;
    border: 1px solid #3B5FCC;
    padding: 0.25rem 0.6rem;
    border-radius: 6px;
}

.expand-cta {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background-color: var(--orange);
    color: var(--ink) !important;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 0.95rem;
    padding: 0.7rem 1.1rem;
    border-radius: 9px;
    margin-top: auto;
    transition: background-color 0.18s ease;
}

.expand-card:hover .expand-cta {
    background-color: var(--orange-hover);
}

/* =========================================================
   CHIPS, HEADINGS, FORMS & FOOTER
   ========================================================= */
.skill-chip {
    display: inline-block;
    background-color: #0D1C45;
    color: var(--text-light) !important;
    border: 2px solid #3B5FCC;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 0.85rem;
    padding: 0.35rem 0.8rem;
    border-radius: 8px;
    margin: 0.2rem 0.35rem 0.2rem 0;
}

.skill-chip-orange {
    display: inline-block;
    background-color: var(--orange);
    color: var(--ink) !important;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 0.85rem;
    padding: 0.35rem 0.8rem;
    border-radius: 8px;
    margin: 0.2rem 0.35rem 0.2rem 0;
}

.section-heading {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.85rem;
    font-weight: 700;
    color: var(--text-light) !important;
    margin: 0 0 0.4rem 0;
    display: flex;
    align-items: center;
    gap: 0.6rem;
}

.section-bar {
    width: 56px;
    height: 5px;
    background-color: var(--orange);
    border-radius: 3px;
    margin-bottom: 1.25rem;
}

/* Streamlit native buttons styled in bold orange + dark text */
.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {
    background-color: var(--orange) !important;
    color: var(--ink) !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    border: 2px solid var(--orange) !important;
    border-radius: 10px !important;
    padding: 0.65rem 1.4rem !important;
    transition: transform 0.16s ease, background-color 0.16s ease !important;
}

.stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {
    background-color: var(--orange-hover) !important;
    border-color: var(--orange-hover) !important;
    color: var(--ink) !important;
    transform: translateY(-2px);
}

/* Contact Form Container & Inputs */
[data-testid="stForm"] {
    background-color: #14275E !important;
    border: 2px solid var(--blue-border) !important;
    border-radius: 16px !important;
    padding: 1.5rem !important;
}

.stTextInput input, .stTextArea textarea {
    background-color: #0D1B42 !important;
    color: var(--text-light) !important;
    border: 2px solid #3B5FCC !important;
    border-radius: 10px !important;
    font-size: 1rem !important;
}

.stTextInput input::placeholder, .stTextArea textarea::placeholder {
    color: #93C5FD !important;
}

.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: var(--orange) !important;
    box-shadow: 0 0 0 2px rgba(249, 115, 22, 0.4) !important;
}

/* Footer (Shade: --blue-footer) */
.site-footer {
    margin-top: 3rem;
    background-color: var(--blue-footer);
    color: var(--text-soft) !important;
    border: 2px solid #1E3A8A;
    border-radius: 14px;
    padding: 1.25rem 1.75rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.75rem;
    font-size: 0.9rem;
}

.site-footer a {
    color: #FDBA74 !important;
    font-weight: 600;
    text-decoration: none;
}

/* Responsive mobile layout */
@media (max-width: 860px) {
    .expand-grid {
        flex-direction: column;
        min-height: auto;
    }
    .expand-grid:hover .expand-card,
    .expand-grid .expand-card:hover {
        flex: 1 1 auto;
    }
    .hero-box {
        padding: 1.8rem 1.4rem;
    }
}
</style>
"""
