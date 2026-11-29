# Left-rail Navigation, Resume, Projects & Contact Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Turn `index.html` into a single page with a sticky FloorPov-style left rail and add Resume, Projects and Contact sections.

**Architecture:** Everything stays in `index.html` (its CSS is already inline in a `<style>` block; follow that). The page becomes a two-column grid: a sticky `<nav class="rail">` and a `<main>` of `<section id=…>` blocks. A small inline script uses `IntersectionObserver` to set `aria-current="true"` on the rail link of the section in view. Below 900px the rail collapses into a fixed top bar with a menu button.

**Tech Stack:** Plain HTML/CSS/vanilla JS, GitHub Pages. Verification with the preinstalled Playwright (Node), via a throwaway script that is not committed.

**Spec:** `docs/superpowers/specs/2026-11-29-left-nav-resume-design.md`

## Global Constraints

- Maxwell's phone number must not appear in any committed file (HTML or PDF).
- No Security+ claim: certification copy reads Network+ held, Security+ in progress.
- No build step, no new dependencies, no framework. Course subpages (`*/**.html`) unchanged.
- Keep existing tokens (`--ink`, `--paper`, `--amber`, `--amber-bright`, `--teal`, `--teal-bright`, …) and fonts (Fraunces, Inter, IBM Plex Mono).
- **Nothing is committed until Maxwell has reviewed the preview.** Commit steps run only after approval.

## Review Focus

1. **375px phone width** — no horizontal page scroll; the menu button opens/closes the rail; tapping a link closes it and lands on the section.
2. **Deep link** (`index.html#ethical-hacking`) — the section heading is visible, not hidden under the mobile top bar (`scroll-margin-top`).
3. **Short final section** — scrolled to the bottom, the rail highlights Contact, not the course above it.
4. **Bio expanded** — while scrolling through the long open bio, the highlight stays on About.
5. **JavaScript disabled** — rail links still jump to sections; on mobile the rail links are still reachable.

---

### Task 1: Redacted resume PDF

**Files:**
- Create: `assets/MaxwellKing_Resume.pdf` (output of the redaction already done in this session: the Aug 2026 resume with the contact line re-set as `Tampa, FL  |  jacobmaxking@proton.me  |  github.com/Catcam-fun`, Carlito-Regular 9.5pt, #444444, centred)

- [ ] **Step 1:** Copy the redacted PDF into `assets/MaxwellKing_Resume.pdf`.
- [ ] **Step 2: Verify** — `pdftotext assets/MaxwellKing_Resume.pdf -` output does not contain the phone number, and with PyMuPDF the concatenated raw streams don't either (the digits live only in the uncommitted scratch verify script).

### Task 2: Layout shell + rail + scroll highlight

**Files:**
- Modify: `index.html` (whole `<body>` restructure; header copy moves into the About section; existing sections get ids)

**Interfaces:**
- Produces: section ids `about`, `resume`, `projects`, `capstone`, `os-security`, `forensics`, `database`, `ethical-hacking`, `contact`; each rail link is `<a href="#<id>">` inside `nav.rail`; the active one carries `aria-current="true"`. Rail group labels: `PORTFOLIO` (About, Resume, Projects), `COURSEWORK` (five courses), then Contact.
- The five existing `.folder` cards become one per section (each course gets its own section, same card markup, still in a grid that is fine with one card at a time — max-width ~640px).

- [ ] **Step 1: Write the verification script** (`$SCRATCH/verify.js`, Playwright, file:// URL of `index.html`) asserting:
  - all 9 ids exist and every rail `href` resolves to one;
  - clicking the Ethical Hacking rail link → that link has `aria-current="true"`, and section's top is within the viewport;
  - `window.scrollTo(0, document.body.scrollHeight)` → Contact link is current (Review Focus 3);
  - open `details.bio`, scroll to its midpoint → About link is current (Review Focus 4);
  - at 375×812: `document.documentElement.scrollWidth <= 375`; menu button toggles rail visibility; clicking a rail link hides it (Review Focus 1);
  - at 375×812, `goto(index.html#ethical-hacking)` → section heading's `getBoundingClientRect().top >= topBarHeight` (Review Focus 2);
  - `javaScriptEnabled:false` context: clicking a rail link changes `location.hash` and scrolls (Review Focus 5).
- [ ] **Step 2: Run** `node $SCRATCH/verify.js` → fails (no rail yet).
- [ ] **Step 3: Implement.** Grid `grid-template-columns: 240px 1fr`; rail `position:sticky; top:0; height:100vh`, background slightly lighter than `--ink`, each item a small inline-SVG icon (16px, `currentColor`) + label, active item: amber left bar + amber text. Highlight: `IntersectionObserver` with `rootMargin: "-40% 0px -55% 0px"`, plus a bottom-of-page check forcing Contact. Sections get `scroll-margin-top` equal to mobile bar height (≈64px) under 900px. Mobile: fixed top bar with name + `<button aria-expanded aria-controls="rail">`; without JS the rail renders as a static list under the bar (hide only when `html.js` is set).
- [ ] **Step 4: Run** verify → all rail/layout checks pass.

### Task 3: Resume, Projects, Contact sections + copy fixes

**Files:**
- Modify: `index.html`

**Interfaces:**
- Consumes: section ids `resume`, `projects`, `contact` from Task 2; `assets/MaxwellKing_Resume.pdf` from Task 1.

- [ ] **Step 1: Extend verify.js:** `#resume` contains "Network+" and a link `href="assets/MaxwellKing_Resume.pdf"` with `download`; `#projects` contains links to `https://floorpov.gg`, `https://github.com/Catcam-fun/warcraftlogs-tracker`, `https://github.com/Catcam-fun/LLM-orchestrator`; `#contact` contains `mailto:jacobmaxking@proton.me`, the LinkedIn URL and GitHub URL; whole page text contains neither the phone number nor `/Security\+ certifications/` nor `/completed both/`.
- [ ] **Step 2: Run** → fails.
- [ ] **Step 3: Implement.**
  - **Resume:** paper card (`.bio-text`-style) with the resume's content verbatim (Education, Certifications, Technical Skills, Technical Projects, Work Experience); header line `Tampa, FL · jacobmaxking@proton.me · github.com/Catcam-fun`; Certifications: `CompTIA Network+ (2231a961735c4d15a03b0a8f07d57cad)` and `CompTIA Security+ — in progress`. "Download PDF" button styled like `.open-btn`.
  - **Projects:** two cards (reuse `.folder` look), each: title, dates, the resume's one-line description, stack line, links.
  - **Contact:** short line + three links (Email, LinkedIn, GitHub).
  - **Copy fixes:** About paragraph 1 → "…and I hold the CompTIA Network+ certification and am working toward Security+." Bio paragraph 3 → replace "and completed both the CompTIA Network+ and Security+ certifications" with "earned the CompTIA Network+ certification, and am close to finishing Security+". Bio "from the Network+ and Security+ certifications I've already completed" → "from Network+ and Security+". Footer → "Updated November 2026". Meta description adds "resume".
- [ ] **Step 4: Run** verify → all pass. Screenshot desktop (1400×900) and phone (iPhone 13) for review.

### Task 4: Preview and commit

- [ ] **Step 1:** Publish a private preview (Artifact) of `index.html` with `assets/profile.jpg` and `assets/MaxwellKing_Resume.pdf`; note that course-page links won't resolve in the preview.
- [ ] **Step 2:** Wait for Maxwell's review; apply requested changes; re-run verify.
- [ ] **Step 3 (after approval):** `git add index.html assets/MaxwellKing_Resume.pdf docs/superpowers/plans/` → commit → push to `claude/compassionate-babbage-dof6n8`.
