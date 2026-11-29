# Left-rail navigation, Resume, Projects and Contact — design

## Intent
The portfolio is mostly read by recruiters, who need to find the resume, projects and
coursework quickly. Today `index.html` is one long scroll with no navigation. Keep it a
single page, but add a FloorPov.gg-style left rail so any section is one click away, and
add Resume, Projects and Contact sections.

## Goals
- Sticky left rail (dark, logo/name, small group labels, icon + text items, amber
  highlight on the active item) that scrolls to sections on the same page and highlights
  the section currently in view.
- Section order: **About** (first — Maxwell's call) → **Resume** → **Projects** →
  **Coursework** (Senior Capstone, OS Security, Digital Forensics, Database Concepts,
  Ethical Hacking, each its own rail item) → **Contact**.
- Resume rendered as HTML on the page (from the Aug 2026 resume), with a
  "Download PDF" button.
- Projects: cards for FloorPov.gg and the LLM Orchestration Harness, linking to the live
  site and GitHub repos (`Catcam-fun/warcraftlogs-tracker`, `Catcam-fun/LLM-orchestrator`).
- Contact: email (jacobmaxking@proton.me), LinkedIn, GitHub.
- On phone widths the rail becomes a top bar with a menu button.

## Non-goals
- No change to the individual lab/paper pages (they keep their back link; no rail there).
- No framework or build step; stays plain HTML/CSS/JS served by GitHub Pages.

## Anti-goals
- **Phone number must not appear anywhere public** — not on the page, not in the PDF.
- Don't claim Security+ until it's earned.

## Decisions
- **Approach (picked):** single `index.html`, sticky CSS rail, a few lines of vanilla JS
  (IntersectionObserver) for the active highlight. Rejected: no-JS rail (loses the
  highlight); rewriting in React/a framework (redoes every subpage for no gain).
- **PDF:** the Aug 2026 resume PDF with the phone number removed from the content stream
  (redacted, contact line re-set centered in Carlito 9.5pt #444) — saved as
  `assets/MaxwellKing_Resume.pdf`.
- **Security+ wording:** About Me and the bio change from "hold … Security+" / "completed
  both" to Network+ held, Security+ in progress. One-line edit once it's passed.
- Keep the existing palette (ink/paper/amber/teal) and fonts (Fraunces, Inter, IBM Plex Mono).

## Left to the builder
Exact icons (inline SVG), rail width, how the resume is styled within the paper-card look,
and the footer "Updated" date.
