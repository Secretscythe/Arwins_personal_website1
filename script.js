/*
 * script.js — Renders Arwin's minimalist portfolio from projects-data.js,
 * handles Explore project detail views, and submits the contact survey.
 */

(function () {
  const data = window.PORTFOLIO_DATA;
  if (!data) return;

  const portfolioView = document.getElementById("portfolio-view");
  const detailView = document.getElementById("project-detail");

  function esc(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function renderMediaTag(media, mediaType, alt, controls) {
    const isVideo = mediaType === "video" || /\.(mp4|webm|mov)$/i.test(media);
    if (isVideo) {
      return `<video src="${esc(media)}" ${controls ? "controls" : "muted loop playsinline"} preload="metadata"></video>`;
    }
    return `<img src="${esc(media)}" alt="${esc(alt)}" loading="lazy" />`;
  }

  // 1. Populate Profile, Intro, About & Contact Info
  function renderProfile() {
    const { profile } = data;
    document.getElementById("brand-name").textContent = profile.name;
    document.getElementById("footer-name").textContent = profile.name;
    document.getElementById("intro-statement").textContent = profile.intro;
    document.getElementById("about-copy").textContent = profile.about;

    const avatarSlot = document.getElementById("avatar-slot");
    if (profile.avatar) {
      avatarSlot.innerHTML = `<img src="${esc(profile.avatar)}" alt="${esc(profile.name)}" />`;
    } else {
      avatarSlot.textContent = profile.name.charAt(0).toUpperCase();
    }

    const skillsList = document.getElementById("skills-list");
    skillsList.innerHTML = profile.skills
      .map(
        (group) => `
        <div>
          <dt>${esc(group.label)}</dt>
          <dd>${esc(group.items)}</dd>
        </div>`
      )
      .join("");

    const c = profile.contact;
    const contactDetails = document.getElementById("contact-details");
    const phoneHref = c.phone.replace(/[^\d+]/g, "");
    const linkedinBlock = c.linkedin
      ? `<div>
          <span class="contact-item-label">LinkedIn</span>
          <a class="contact-item-value" href="${esc(c.linkedin)}" target="_blank" rel="noopener">${esc(c.linkedin)}</a>
        </div>`
      : "";
    contactDetails.innerHTML = `
      <div>
        <span class="contact-item-label">Email</span>
        <a class="contact-item-value" href="mailto:${esc(c.email)}">${esc(c.email)}</a>
      </div>
      <div>
        <span class="contact-item-label">Phone</span>
        <a class="contact-item-value" href="tel:${esc(phoneHref)}">${esc(c.phone)}</a>
      </div>
      <div>
        <span class="contact-item-label">GitHub</span>
        <a class="contact-item-value" href="${esc(c.github)}" target="_blank" rel="noopener">${esc(c.github)}</a>
      </div>
      ${linkedinBlock}
    `;

    const topicSelect = document.getElementById("topic");
    topicSelect.innerHTML = data.surveyTopics
      .map((t) => `<option value="${esc(t)}">${esc(t)}</option>`)
      .join("");
  }

  // 2. Render Projects List
  function renderProjectsList() {
    const container = document.getElementById("projects-list");
    container.innerHTML = data.projects
      .map(
        (proj) => `
        <article class="project-row">
          <div class="project-info">
            <span class="mono-kicker">${esc(proj.category)}</span>
            <h2 class="project-title">
              <a href="#project/${esc(proj.id)}">${esc(proj.title)}</a>
            </h2>
            <div class="project-preview-copy">
              <p class="project-short-desc">${esc(proj.shortDescription)}</p>
              <div class="project-tools-inline">${proj.tools.map(esc).join(" · ")}</div>
            </div>
            <a class="outline-btn" href="#project/${esc(proj.id)}">Explore</a>
          </div>
          <a class="project-media-link" href="#project/${esc(proj.id)}" aria-label="Explore ${esc(proj.title)}">
            ${renderMediaTag(proj.media, proj.mediaType, proj.title, false)}
          </a>
        </article>`
      )
      .join("");
  }

  // 3. Render Full Project Detail View
  function openProjectDetail(projectId) {
    const proj = data.projects.find((p) => p.id === projectId);
    if (!proj) {
      closeProjectDetail();
      return;
    }

    let galleryHtml = "";
    if (proj.hasGallery && Array.isArray(data.keycapGallery)) {
      const items = data.keycapGallery
        .map(
          (item) => `
          <div class="gallery-item">
            <figure>
              ${renderMediaTag(item.media, item.mediaType, item.name, true)}
              <figcaption>
                <strong>${esc(item.name)}</strong>
                <span>${esc(item.notes)}</span>
              </figcaption>
            </figure>
          </div>`
        )
        .join("");

      galleryHtml = `
        <div class="gallery-section">
          <span class="mono-kicker">Gallery</span>
          <h2 class="section-title">Keycap designs</h2>
          <div class="gallery-grid">${items}</div>
        </div>
      `;
    }

    detailView.innerHTML = `
      <a class="back-link" href="#projects" id="back-to-portfolio">← Back to portfolio</a>
      <div><span class="mono-kicker">${esc(proj.category)}</span></div>
      <h1 class="detail-title">${esc(proj.title)}</h1>
      <div class="detail-tools">${proj.tools.map(esc).join(" · ")}</div>
      <div class="detail-media">
        ${renderMediaTag(proj.media, proj.mediaType, proj.title, true)}
      </div>
      <div class="detail-columns">
        <div>
          <h3>Overview</h3>
          <p>${esc(proj.fullDescription)}</p>
        </div>
        <div>
          <h3>What I learned</h3>
          <p>${esc(proj.whatILearned)}</p>
        </div>
      </div>
      ${galleryHtml}
    `;

    portfolioView.hidden = true;
    detailView.hidden = false;
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function closeProjectDetail() {
    detailView.hidden = true;
    portfolioView.hidden = false;
  }

  // 4. Weighted physics-eased smooth scroll (heavy momentum + cushioned settle)
  let scrollRafId = null;

  function cancelWeightedScroll() {
    if (scrollRafId !== null) {
      cancelAnimationFrame(scrollRafId);
      scrollRafId = null;
    }
  }

  // Never fight the user if they touch the wheel/trackpad/touchscreen mid-glide
  window.addEventListener("wheel", cancelWeightedScroll, { passive: true });
  window.addEventListener("touchstart", cancelWeightedScroll, { passive: true });
  window.addEventListener("keydown", (e) => {
    if (["ArrowUp", "ArrowDown", "PageUp", "PageDown", "Space", "Home", "End"].includes(e.code)) {
      cancelWeightedScroll();
    }
  });

  function weightedScrollTo(targetY) {
    cancelWeightedScroll();
    const maxScroll = Math.max(0, document.documentElement.scrollHeight - window.innerHeight);
    const destY = Math.max(0, Math.min(targetY, maxScroll));
    const startY = window.scrollY || window.pageYOffset || 0;
    const distance = destY - startY;

    if (Math.abs(distance) < 2) return;

    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      window.scrollTo(0, destY);
      return;
    }

    // Scale duration by distance so long dives feel weighty and short hops stay crisp
    const duration = Math.min(1300, Math.max(820, Math.abs(distance) * 0.6));
    const startTime = performance.now();

    // Krillion-style weighted lure curve: cubic-bezier(0.76, 0, 0.14, 1)
    // Heavy slow start -> fast plunge -> abrupt water-drag catch -> slow gentle stop
    function cubicBezierY(t, p1x, p1y, p2x, p2y) {
      const cx = 3 * p1x;
      const bx = 3 * (p2x - p1x) - cx;
      const ax = 1 - cx - bx;
      const cy = 3 * p1y;
      const by = 3 * (p2y - p1y) - cy;
      const ay = 1 - cy - by;

      function sampleX(u) { return ((ax * u + bx) * u + cx) * u; }
      function sampleDX(u) { return (3 * ax * u + 2 * bx) * u + cx; }
      function sampleY(u) { return ((ay * u + by) * u + cy) * u; }

      let u = t;
      for (let i = 0; i < 6; i++) {
        const dx = sampleDX(u);
        if (Math.abs(dx) < 1e-6) break;
        u -= (sampleX(u) - t) / dx;
      }
      u = Math.max(0, Math.min(1, u));
      return sampleY(u);
    }

    function step(now) {
      const elapsed = now - startTime;
      const progress = Math.min(1, elapsed / duration);
      const eased = cubicBezierY(progress, 0.76, 0, 0.14, 1);
      const nextY = startY + distance * eased;
      window.scrollTo(0, nextY);
      if (document.scrollingElement) {
        document.scrollingElement.scrollTop = nextY;
      }

      if (progress < 1) {
        scrollRafId = requestAnimationFrame(step);
      } else {
        scrollRafId = null;
      }
    }

    scrollRafId = requestAnimationFrame(step);
  }

  function scrollToSection(hash) {
    if (!hash || hash === "#" || hash === "#home") {
      weightedScrollTo(0);
      return;
    }
    const el = document.querySelector(hash);
    if (!el) return;
    const rect = el.getBoundingClientRect();
    const currentY = window.scrollY || window.pageYOffset || 0;
    weightedScrollTo(currentY + rect.top - 56);
  }

  function setupWeightedNav() {
    const siteNav = document.querySelector(".site-nav");
    if (siteNav) {
      const updateNavBubble = () => {
        const y = window.scrollY || window.pageYOffset || 0;
        siteNav.classList.toggle("is-scrolled", y > 36);
      };
      window.addEventListener("scroll", updateNavBubble, { passive: true });
      updateNavBubble();
    }

    const navLinks = document.querySelectorAll('.site-nav a[href^="#"], #brand-link');
    navLinks.forEach((link) => {
      link.addEventListener("click", (e) => {
        e.preventDefault();
        const hash = link.getAttribute("href") || "#home";
        const wasInDetail = !detailView.hidden;

        if (wasInDetail) {
          closeProjectDetail();
          if (window.location.hash.startsWith("#project/")) {
            history.replaceState(null, "", hash);
          }
          requestAnimationFrame(() => scrollToSection(hash));
        } else {
          scrollToSection(hash);
        }
      });
    });
  }

  // 5. Hash Router for #project/<id> vs single-page anchors
  function handleRoute() {
    const hash = window.location.hash || "";
    if (hash.startsWith("#project/")) {
      const projectId = hash.replace("#project/", "").trim();
      openProjectDetail(projectId);
    } else {
      closeProjectDetail();
      if (hash && hash !== "#") {
        requestAnimationFrame(() => scrollToSection(hash));
      }
    }
  }

  // 5. Contact Survey Form Validation & Formspree Submission
  function isValidContact(value) {
    const v = value.trim();
    const emailOk = /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v);
    const digits = v.replace(/\D/g, "");
    const phoneOk = digits.length >= 7 && digits.length <= 15 && /^[\d\s\-()+.]+$/.test(v);
    return emailOk || phoneOk;
  }

  function setupContactForm() {
    const form = document.getElementById("contact-form");
    const status = document.getElementById("form-status");
    const submitBtn = document.getElementById("submit-btn");

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      status.className = "form-status";

      const fullName = form.full_name.value.trim();
      const contact = form.contact.value.trim();
      const topic = form.topic.value;
      const message = form.message.value.trim();

      if (!fullName || !contact || !message) {
        status.textContent = "Please fill in all required fields.";
        status.classList.add("is-error");
        return;
      }

      if (!isValidContact(contact)) {
        status.textContent = "Please enter a valid email address or phone number.";
        status.classList.add("is-error");
        return;
      }

      if (!data.formspreeEndpoint || data.formspreeEndpoint.includes("YOUR_FORM_ID")) {
        status.textContent = "Form ready — add your Formspree URL in projects-data.js to receive emails.";
        return;
      }

      submitBtn.disabled = true;
      status.textContent = "Sending...";

      try {
        const resp = await fetch(data.formspreeEndpoint, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
            Accept: "application/json",
          },
          body: JSON.stringify({ full_name: fullName, contact, topic, message }),
        });

        if (resp.ok) {
          status.textContent = "Message sent — I'll reply faster than my 3D printer finishes a benchy.";
          status.classList.add("is-success");
          form.reset();
        } else {
          status.textContent = "Something went wrong. Please try again.";
          status.classList.add("is-error");
        }
      } catch (err) {
        status.textContent = "Network error — could not send message.";
        status.classList.add("is-error");
      } finally {
        submitBtn.disabled = false;
      }
    });
  }

  // 6. Subtle humor & interactive Easter eggs (minimalist, zero clutter)
  function setupEasterEggs() {
    const quips = [
      "Currently: hoping my 3D print doesn't turn into spaghetti. (click for more)",
      "My Arduino builds have a 100% success rate — if we ignore attempts 1 through 12.",
      "AI Lab officer: teaching machines to think so I have more time to print keycaps.",
      "Warning: asking about my keycaps may trigger a 20-minute lecture on MX stems.",
      "Fluent in Python, Java, a little JavaScript, and turning things off and back on.",
      "Game design philosophy: if it's a bug, call it an advanced mechanic.",
      "Still clicking? You definitely pass the curiosity check.",
    ];

    const witTrigger = document.getElementById("wit-trigger");
    const witText = document.getElementById("wit-text");
    const toast = document.getElementById("achievement-toast");
    let witIndex = 0;
    let totalClicks = 0;

    function showToast(msg) {
      toast.textContent = msg;
      toast.hidden = false;
      clearTimeout(toast._timer);
      toast._timer = setTimeout(() => {
        toast.hidden = true;
      }, 4200);
    }

    if (witTrigger && witText) {
      witTrigger.addEventListener("click", () => {
        witIndex = (witIndex + 1) % quips.length;
        totalClicks++;
        witText.textContent = quips[witIndex];
        if (totalClicks === 7) {
          showToast("ACHIEVEMENT UNLOCKED: Read every single joke. Hire this kid.");
        }
      });
    }

    // Tiny interactive [ESC] keycap in the footer
    const keycapBtn = document.getElementById("keycap-egg");
    const keycapMsg = document.getElementById("keycap-egg-msg");
    const thocks = [
      "thock.",
      "clack.",
      "deep thock.",
      "okay, you clearly need a custom keycap.",
      "seriously, check out the Keycaps project above.",
      "Mountain Ridge High School · AI Lab",
    ];
    let keyClicks = 0;

    if (keycapBtn && keycapMsg) {
      keycapBtn.addEventListener("click", () => {
        keycapMsg.textContent = thocks[keyClicks % thocks.length];
        keyClicks++;
        if (keyClicks === 5) {
          showToast("ACHIEVEMENT UNLOCKED: Certified Keycap Tester (+10 XP)");
        }
      });
    }
  }

  // 7. Animated light-blue wave blob behind suit-cutout.png
  function setupHeroBlob() {
    const pathEl = document.getElementById("hero-blob-path");
    if (!pathEl) return;

    const cx = 180;
    const cy = 180;
    const numPoints = 20;
    const tau = Math.PI * 2;
    const reducedMotionQuery = window.matchMedia("(prefers-reduced-motion: reduce)");

    function buildBlobPath(t) {
      const pts = [];
      for (let i = 0; i < numPoints; i++) {
        const theta = (i / numPoints) * tau;
        // Plush 5-lobe cloud silhouette: gentle dip behind head, twin top lobes, wide side lobes, rounded bottom
        const baseR = 122 + 21 * Math.cos(5 * (theta - Math.PI / 2));
        // Two gentle traveling sine waves with whole-number ripple counts (seamless loop)
        const wave1 = 4.5 * Math.sin(3 * theta + t * (tau / 4.8));
        const wave2 = 3.2 * Math.sin(4 * theta - t * (tau / 6.5));
        const r = baseR + wave1 + wave2;
        pts.push({
          x: cx + r * 1.06 * Math.cos(theta),
          y: cy + r * 0.96 * Math.sin(theta),
        });
      }

      // Join closed loop of 16 points with C1-smooth cubic Bezier curves (Catmull-Rom)
      let d = `M ${pts[0].x.toFixed(2)} ${pts[0].y.toFixed(2)}`;
      for (let i = 0; i < numPoints; i++) {
        const p0 = pts[(i - 1 + numPoints) % numPoints];
        const p1 = pts[i];
        const p2 = pts[(i + 1) % numPoints];
        const p3 = pts[(i + 2) % numPoints];

        const cp1x = p1.x + (p2.x - p0.x) / 6;
        const cp1y = p1.y + (p2.y - p0.y) / 6;
        const cp2x = p2.x - (p3.x - p1.x) / 6;
        const cp2y = p2.y - (p3.y - p1.y) / 6;

        d += ` C ${cp1x.toFixed(2)} ${cp1y.toFixed(2)}, ${cp2x.toFixed(2)} ${cp2y.toFixed(2)}, ${p2.x.toFixed(2)} ${p2.y.toFixed(2)}`;
      }
      return d + " Z";
    }

    // Draw initial frame immediately
    pathEl.setAttribute("d", buildBlobPath(0));
    if (reducedMotionQuery.matches) return;

    let rafId = null;
    const startTime = performance.now();

    function frame(now) {
      const elapsed = (now - startTime) / 1000;
      pathEl.setAttribute("d", buildBlobPath(elapsed));
      rafId = requestAnimationFrame(frame);
    }

    rafId = requestAnimationFrame(frame);

    reducedMotionQuery.addEventListener("change", (e) => {
      if (e.matches && rafId !== null) {
        cancelAnimationFrame(rafId);
        rafId = null;
      } else if (!e.matches && rafId === null) {
        rafId = requestAnimationFrame(frame);
      }
    });
  }

  renderProfile();
  renderProjectsList();
  setupWeightedNav();
  setupContactForm();
  setupEasterEggs();
  setupHeroBlob();
  window.addEventListener("hashchange", handleRoute);
  handleRoute();
})();
