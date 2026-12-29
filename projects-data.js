/*
 * projects-data.js — ONE EASY-TO-EDIT FILE FOR ARWIN'S PORTFOLIO
 * ==============================================================
 * Edit this file to update your bio, contact info, projects,
 * photos/videos, keycap gallery, and Formspree URL.
 *
 * MEDIA TIPS:
 * - Put photos (.jpg, .png, .webp) or videos (.mp4, .webm) in the `images/` folder.
 * - Set `media: "images/your-file.jpg"` or `"images/your-demo.mp4"`.
 * - Set `mediaType: "image"` or `"video"`.
 */

window.PORTFOLIO_DATA = {
  // Paste your free Formspree URL here (e.g. "https://formspree.io/f/abcd1234")
  formspreeEndpoint: "https://formspree.io/f/YOUR_FORM_ID",

  profile: {
    name: "Arwin",
    // Optional: drop a square headshot at images/avatar.jpg and set avatar: "images/avatar.jpg"
    avatar: "",
    intro:
      "I'm Arwin, a high school maker and developer building hardware with Arduino and 3D printing, designing custom keycaps, and exploring game design and AI.",
    about:
      "I am currently enrolled at Mountain Ridge High School, where I serve as an officer for AI Lab — a club where we use AI in different scenarios to create something new. Outside of AI Lab, I design and build physical projects with Arduino and my 3D printer, run a small keycap business making original designs for friends, and code in Python, Java, and JavaScript.",
    skills: [
      { label: "Hardware", items: "Arduino, 3D Printing, Custom Keycap Design, Prototyping" },
      { label: "Software", items: "Python, Java, JavaScript, Game Design, AI Lab" },
    ],
    contact: {
      email: "[PLACEHOLDER: your.email@example.com]",
      phone: "[PLACEHOLDER: (555) 000-0000 (optional)]",
      github: "https://github.com/Secretscythe",
      linkedin: "[PLACEHOLDER: https://linkedin.com/in/YOUR_PROFILE]",
    },
  },

  // Three main projects (each row subtly expands on hover; click Explore to open full view)
  projects: [
    {
      id: "arduino-3d",
      category: "Hardware",
      title: "[PLACEHOLDER: Arduino & 3D printed build]",
      shortDescription:
        "[PLACEHOLDER: A short 1–2 sentence summary of what this Arduino and 3D printed project does.]",
      fullDescription:
        "[PLACEHOLDER: Describe how you designed and built this project — the problem it solves, how the 3D printed enclosure or parts fit with the Arduino electronics, and how it works.]",
      tools: ["Arduino", "3D Printer", "[PLACEHOLDER: CAD / Sensors]"],
      whatILearned:
        "[PLACEHOLDER: Share 1–2 things you learned while wiring, printing, or debugging this build.]",
      media: "images/minimal-arduino.svg",
      mediaType: "image", // Change to "video" for .mp4 / .webm
    },
    {
      id: "keycap-business",
      category: "Keycaps",
      title: "Custom 3D-printed keycap designs",
      shortDescription:
        "Original mechanical keyboard keycaps designed on my 3D printer and sold to friends as I build my own keycap business.",
      fullDescription:
        "I model, print, and test custom keycaps from scratch — iterating on MX stem tolerances, ergonomics, and surface finish before selling them to friends. [PLACEHOLDER: Add details on your filament, resin, or how people can request a custom design.]",
      tools: ["3D Printer", "3D Modeling", "Prototyping", "Small Business"],
      whatILearned:
        "[PLACEHOLDER: Share what you learned about tight mechanical tolerances, finishing prints, and taking orders from friends.]",
      media: "images/minimal-keycaps.svg",
      mediaType: "image",
      hasGallery: true,
    },
    {
      id: "code-gamedev",
      category: "Code & Games",
      title: "[PLACEHOLDER: Python / Java / Game design project]",
      shortDescription:
        "[PLACEHOLDER: A short 1–2 sentence summary of your game design, Python, Java, or AI Lab project.]",
      fullDescription:
        "[PLACEHOLDER: Explain the mechanics, architecture, or features you built and what makes it interesting.]",
      tools: ["Python", "Java", "JavaScript", "Game Design"],
      whatILearned:
        "[PLACEHOLDER: Share what you learned about programming structure, debugging, or designing game feel.]",
      media: "images/minimal-code.svg",
      mediaType: "image",
    },
  ],

  // Keycap designs gallery (shown inside the Custom Keycaps project detail view)
  keycapGallery: [
    {
      name: "[PLACEHOLDER: Keycap Design 01]",
      notes: "[PLACEHOLDER: Profile, material, inspiration]",
      media: "images/minimal-keycap-1.svg",
      mediaType: "image",
    },
    {
      name: "[PLACEHOLDER: Keycap Design 02]",
      notes: "[PLACEHOLDER: Profile, material, inspiration]",
      media: "images/minimal-keycap-2.svg",
      mediaType: "image",
    },
    {
      name: "[PLACEHOLDER: Keycap Design 03]",
      notes: "[PLACEHOLDER: Profile, material, inspiration]",
      media: "images/minimal-keycap-3.svg",
      mediaType: "image",
    },
  ],

  surveyTopics: [
    "Recruiter / Opportunity",
    "Client / Custom Project",
    "Custom Keycap Order",
    "Game Design / AI Lab Collaboration",
    "Other",
  ],
};
