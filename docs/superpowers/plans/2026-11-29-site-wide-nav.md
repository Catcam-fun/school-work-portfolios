# Site-wide Side Menu Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Put the homepage side menu on all 29 assignment pages, with expandable course lists and a clickable trail.

**Architecture:** `tools/build_nav.py` (stdlib) parses the course folders in `index.html` and writes static menu HTML between markers in all 30 pages. Menu CSS/JS move from `index.html` into `assets/site-nav.css` / `assets/site-nav.js`. Course groups are native `<details>`.

**Tech Stack:** Static HTML/CSS/vanilla JS, Python 3 stdlib, Playwright for checks (uncommitted scratch scripts).

**Spec:** `docs/superpowers/specs/2026-11-29-site-wide-nav-design.md`

## Global Constraints
- No phone number in any committed file. No framework/build service. Assignment content unchanged.
- Menu must be static HTML (no JS needed to appear); arrows work without JS.
- No label that repeats the heading beneath it.
- Execution: inline (Maxwell chose "do it yourself" for this site); preview before pushing to main.

## Review Focus
1. Every menu link on every page resolves (file exists; `#id` exists on index).
2. Phone width on every assignment page: no horizontal scroll; Menu opens/closes.
3. Running the script twice changes nothing (idempotent).
4. Homepage behaviour unchanged (existing 29-check suite stays green; 9 top-level `#` links).
5. JavaScript off on an assignment page: menu visible on desktop, arrows still toggle.

---

### Task 1: Shared menu assets + generator, applied to all pages

**Files:**
- Create: `assets/site-nav.css` (menu, top bar, crumbs, phone rules moved from `index.html`), `assets/site-nav.js` (phone menu + homepage-only scroll highlight, moved from `index.html`), `tools/build_nav.py`
- Modify: `index.html` (remove moved CSS/JS, add markers), all 29 `*/*.html` (markers, `<main class="content">` wrapper, crumbs replace `a.back` + `.byline`)

**Interfaces:**
- Markers: `<!-- site-nav-head:start/end -->` (before `</head>`: stylesheet link + `html.js` script), `<!-- site-nav:start/end -->` (after `<body>`/noise svg: `header.topbar`, `<div class="shell">`, `nav.rail#rail`), `<!-- site-nav:crumbs:start/end -->` (subpages, first thing in `header.top`), `<!-- site-nav:script:start/end -->` (before `</body>`).
- `python3 tools/build_nav.py` → rewrites all marker regions; first run on a page without markers inserts them (`--init` not needed; detects).
- Rail: top items About/Resume/Projects/Contact; course items `li.course-group > a + details[open?] > summary[aria-label="Show <course> assignments"] + ul.sub > li > a`. Current course link `aria-current="location"`, current page `aria-current="page"`. Homepage hrefs `#id`; subpage hrefs `../index.html#id`, `../<course>/<page>.html`.

- [ ] **Step 1:** Write `$SCRATCH/verify_nav.js` covering Review Focus 1–5 plus: on `ethical-hacking/lab05.html` only Ethical Hacking `details` is open, its Lab 5 link has `aria-current="page"`, crumbs read `Portfolio / Ethical Hacking` (full course name from the homepage folder heading), no `a.back`, no `.byline`; on index all course `details` closed.
- [ ] **Step 2:** Run → fails (no menu on subpages).
- [ ] **Step 3:** Implement assets + generator; run generator.
- [ ] **Step 4:** Run `verify_nav.js` and existing `verify.js` → all pass; run generator again → `git diff --stat` unchanged between runs.
- [ ] **Step 5:** Screenshots desktop/phone of a lab page; private preview; commit to dev branch after Maxwell reviews, then push to main.
