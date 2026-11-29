# Site-wide side menu on assignment pages — design

## Intent
Opening a lab or paper currently feels like leaving the portfolio: the 29 assignment pages
have only a "← Portfolio" link. Put the same left side menu on every page so the whole site
feels like one place, and let visitors move lab to lab without going back to the homepage.

## Goals
- Identical side menu on `index.html` and all 29 assignment pages (phone: same top bar + Menu button).
- Each course in the menu has an arrow that expands/collapses its assignment list. Clicking
  the course *name* goes to that course on the homepage (`index.html#<id>`).
- On an assignment page, that course's list is open and the current page is highlighted;
  other courses are collapsed. On the homepage all courses start collapsed; scroll
  highlighting works as today.
- Assignment titles in the menu are the short titles from the homepage folders.
- The "← Portfolio" link and the course label above the title are replaced by one clickable trail:
  `Portfolio / Ethical Hacking`, directly above the page title (ending at the course so the trail does not repeat the title, and the course label would otherwise repeat the trail).

## Non-goals / anti-goals
- No change to assignment content.
- No framework or build service; GitHub Pages serves committed files as-is.
- Must not flash in after load or depend on JavaScript to appear (expand/collapse works without JS).
- Don't repeat labels (Maxwell dislikes a label repeating the heading under it).

## Approach (picked: 1)
1. **Picked —** `tools/build_nav.py` (Python stdlib only) reads the course folders in
   `index.html` (section id, course name, each assignment's href + short title) and writes
   the menu as static HTML between `<!-- site-nav:start -->` / `<!-- site-nav:end -->`
   markers in all 30 pages, computing relative paths per page. Re-run after adding an
   assignment; running it twice changes nothing.
2. Rejected — JS builds the menu at load: flash on every page, second copy of the list,
   no menu without JS.
3. Rejected — load assignments inside the homepage: breaks direct links and printing.

## Structure
- Menu CSS and JS move out of `index.html` into shared `assets/site-nav.css` and
  `assets/site-nav.js`, linked from every page. JS: phone menu (scroll lock, focus trap,
  Escape), and scroll highlighting only on the homepage.
- Course groups use native `<details>` so the arrows work without JS; the current course
  is rendered with `open`.

## Left to the builder
Arrow styling, indentation of sub-items, how long titles wrap in the menu.
