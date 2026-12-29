"""
projects_data.py — ONE EASY-TO-EDIT FILE FOR YOUR PORTFOLIO CONTENT
====================================================================
Edit this file to update your bio, skills, projects, keycap gallery,
resume summary, and contact form endpoint.

MEDIA TIPS:
- Put photos (.png, .jpg, .webp) or videos (.mp4, .webm) inside the `images/` folder.
- Set `"media": "images/your-file.jpg"` or `"images/your-demo.mp4"`.
- Set `"media_type": "image"` or `"media_type": "video"`.
- Put your resume PDF at `assets/Arwin_Resume.pdf`.
"""

# =====================================================================
# 1. CONTACT FORM SETUP (Formspree — Free & Works on Streamlit Cloud)
# =====================================================================
# After creating a free form at https://formspree.io, paste your form
# endpoint URL below (example: "https://formspree.io/f/abcd1234").
FORMSPREE_ENDPOINT = "https://formspree.io/f/YOUR_FORM_ID"


# =====================================================================
# 2. PROFILE, BIO & SKILLS
# =====================================================================
PROFILE = {
    "name": "Arwin",
    "headline": "Hardware Maker, 3D Designer, Keycap Creator & Developer",
    "tagline": (
        "I build hands-on projects with Arduino and 3D printing, design custom keycaps "
        "for my own business, and code in Python, Java, and JavaScript — with a passion for game design."
    ),
    "bio": (
        "Hi, I'm Arwin! I am currently enrolled at Mountain Ridge High School, where I serve as an officer "
        "for AI Lab — a club where we use AI in different scenarios to create something new. "
        "I also design and build physical projects using Arduino and my 3D printer, and I'm launching my own "
        "keycap business where I design custom keycaps and sell them to friends. On the software side, "
        "I code in Python, Java, and a little JavaScript, and I'm also into game design."
    ),
    "skills": {
        "Hardware & Making": ["Arduino", "3D Printing", "Custom Keycap Design", "CAD / Prototyping"],
        "Programming & Game Design": ["Python", "Java", "JavaScript", "Game Design"],
    },
    "social": {
        "email_display": "[PLACEHOLDER: your.email@example.com]",
        "phone_display": "[PLACEHOLDER: (555) 000-0000 (optional)]",
        "github": "https://github.com/Secretscythe",
        "linkedin": "[PLACEHOLDER: https://linkedin.com/in/YOUR_PROFILE]",
    },
}


# =====================================================================
# 3. THREE MAIN INTERACTIVE PROJECT SHOWCASE PANELS
# =====================================================================
# These 3 entries power the large hover-to-expand cards on the
# "About & Projects" page. Clicking any card opens its full detail view.
# Replace the [PLACEHOLDER] text and media paths with your real projects!
PROJECTS = [
    {
        "id": "arduino-3d",
        "number": "01",
        "category": "Arduino & 3D Printing",
        "title": "[PLACEHOLDER: Arduino & 3D Printed Project Title]",
        "short_description": (
            "[PLACEHOLDER: Write a 1–2 sentence summary of what this Arduino + 3D printed project does.]"
        ),
        "full_description": (
            "[PLACEHOLDER: Describe how you designed and built this project — the problem it solves, "
            "how the 3D printed parts fit with the Arduino hardware, and how it works.]"
        ),
        "tools": ["Arduino", "3D Printer", "[PLACEHOLDER: CAD Tool / Sensors]"],
        "what_i_learned": (
            "[PLACEHOLDER: Share 1–2 key things you learned while wiring, printing, or troubleshooting this build.]"
        ),
        "media": "images/placeholder-arduino.svg",
        "media_type": "image",  # Change to "video" if using an .mp4 or .webm file
        "accent_label": "Hardware + Fabrication",
    },
    {
        "id": "keycap-business",
        "number": "02",
        "category": "Custom Keycap Business",
        "title": "Custom 3D-Printed Keycap Designs",
        "short_description": (
            "Original keycap designs created on my 3D printer and sold to friends as I build my own keycap business."
        ),
        "full_description": (
            "I design, print, and test custom mechanical keyboard keycaps from scratch, iterating on stem fit, "
            "profile comfort, and visual detail before selling them to friends. "
            "[PLACEHOLDER: Add details about your print settings, materials, or how friends can order from you.]"
        ),
        "tools": ["3D Printer", "3D Modeling", "Prototyping", "Small Business"],
        "what_i_learned": (
            "[PLACEHOLDER: Share what you learned about tight mechanical tolerances (MX stems), "
            "finishing/post-processing, and selling custom products to customers.]"
        ),
        "media": "images/placeholder-keycap.svg",
        "media_type": "image",  # Change to "video" if using an .mp4 or .webm file
        "accent_label": "Product Design + Gallery",
        "has_gallery": True,  # Displays the Keycap Designs Gallery below the project details
    },
    {
        "id": "code-gamedev",
        "number": "03",
        "category": "Coding & Game Design",
        "title": "[PLACEHOLDER: Python / Java / Game Design Project Title]",
        "short_description": (
            "[PLACEHOLDER: Write a 1–2 sentence summary of your software or game design project.]"
        ),
        "full_description": (
            "[PLACEHOLDER: Explain the mechanics, code structure, or features you built using Python, "
            "Java, or JavaScript, and what makes it fun or useful.]"
        ),
        "tools": ["Python", "Java", "JavaScript", "Game Design"],
        "what_i_learned": (
            "[PLACEHOLDER: Share what you learned about programming logic, debugging, or designing game feel.]"
        ),
        "media": "images/placeholder-gamedev.svg",
        "media_type": "image",  # Change to "video" if using an .mp4 or .webm file
        "accent_label": "Software + Game Design",
    },
]


# =====================================================================
# 4. KEYCAP DESIGNS GALLERY (Shown inside the Keycap Business view)
# =====================================================================
# Add as many dictionaries to this list as you want!
KEYCAP_GALLERY = [
    {
        "name": "[PLACEHOLDER: Keycap Design #1]",
        "notes": "[PLACEHOLDER: Filament / color / inspiration / profile]",
        "media": "images/placeholder-keycap-1.svg",
        "media_type": "image",
    },
    {
        "name": "[PLACEHOLDER: Keycap Design #2]",
        "notes": "[PLACEHOLDER: Filament / color / inspiration / profile]",
        "media": "images/placeholder-keycap-2.svg",
        "media_type": "image",
    },
    {
        "name": "[PLACEHOLDER: Keycap Design #3]",
        "notes": "[PLACEHOLDER: Filament / color / inspiration / profile]",
        "media": "images/placeholder-keycap-3.svg",
        "media_type": "image",
    },
]


# =====================================================================
# 5. SURVEY OPTIONS (Shown on the Contact Survey)
# =====================================================================
SURVEY_TOPICS = [
    "Recruiter / Job Opportunity",
    "Client / Custom Project",
    "Custom Keycap Order",
    "Game Design / Collaboration",
    "Other",
]

