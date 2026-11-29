#!/usr/bin/env python3
"""Write the shared side menu into every page of the portfolio.

Usage:  python3 tools/build_nav.py

The assignment lists come from the course folders on the homepage (index.html):
each <section id="..." class="course"> and the links in its <ul class="exhibits">.
To add an assignment, add it to its folder in index.html, then run this script.
Running it again without changes leaves every file untouched.

The script only rewrites text between these markers in each page:
  <!-- site-nav-head:start/end -->    stylesheet + "js" class, before </head>
  <!-- site-nav:start/end -->         phone top bar, page grid, side menu
  <!-- site-nav:crumbs:start/end -->  trail at the top of assignment pages
  <!-- site-nav:script:start/end -->  menu script, before </body>
An assignment page without markers yet is converted once (its "← Portfolio" link and
course label become the trail, and its content is wrapped for the page grid).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = ROOT / 'index.html'

ICONS = {
    'about': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    'resume': '<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h6"/>',
    'projects': '<path d="m8 8-4 4 4 4M16 8l4 4-4 4M13.5 5l-3 14"/>',
    'capstone': '<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/>',
    'os-security': '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>',
    'forensics': '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    'database': '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
    'ethical-hacking': '<path d="m5 7 5 5-5 5M12 19h7"/>',
    'contact': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
}
PORTFOLIO = [('about', 'About'), ('resume', 'Resume'), ('projects', 'Projects')]
COURSES = [  # (section id on the homepage, short name in the menu and trail)
    ('capstone', 'Senior Capstone'),
    ('os-security', 'OS Security'),
    ('forensics', 'Digital Forensics'),
    ('database', 'Database Concepts'),
    ('ethical-hacking', 'Ethical Hacking'),
]
CONTACT = [('contact', 'Contact')]


def icon(key):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[key]}</svg>'


def read_courses(index_html):
    """From the homepage folders: ({section id: [(href from site root, short title html), ...]},
    {section id: full course name from the folder heading})."""
    courses, full_names = {}, {}
    for cid, _ in COURSES:
        m = re.search(rf'<section id="{re.escape(cid)}" class="course">(.*?)</section>', index_html, re.S)
        if not m:
            sys.exit(f'index.html: no <section id="{cid}" class="course"> folder found (nothing was changed)')
        folder = m.group(1)
        heading = re.search(r'<h2>(.*?)</h2>', folder, re.S)
        exhibits = re.search(r'<ul class="exhibits">(.*?)</ul>', folder, re.S)
        if not heading or not exhibits:
            sys.exit(f'index.html: folder "{cid}" needs an <h2> and a <ul class="exhibits"> (nothing was changed)')
        items = re.findall(r'<li><a href="([^"#]+)"><span class="idx">[^<]*</span>\s*(.*?)</a></li>', exhibits.group(1), re.S)
        entries = len(re.findall(r'<li[\s>]', exhibits.group(1)))
        if not items or len(items) != entries:
            sys.exit(f'index.html: folder "{cid}" has {entries} entries but only {len(items)} match the expected\n'
                     '  <li><a href="folder/page.html"><span class="idx">NN</span> Title</a></li>  (nothing was changed)')
        courses[cid] = [(href, ' '.join(title.split())) for href, title in items]
        full_names[cid] = ' '.join(heading.group(1).split())
    return courses, full_names


def page_context(rel, courses):
    """(link prefix to site root, current course id or None, current page href or None)."""
    if rel == 'index.html':
        return '', None, None
    for cid, items in courses.items():
        for href, _ in items:
            if href == rel:
                return '../' * rel.count('/'), cid, href
    return None


def nav_html(rel, courses):
    prefix, cur_course, cur_page = page_context(rel, courses)
    home = '' if not prefix else prefix + 'index.html'

    def top_link(key, label):
        return f'    <li><a href="{home}#{key}">{icon(key)}{label}</a></li>'

    lines = [
        '<header class="topbar">',
        f'  <a class="brand" href="{home}#about"><span class="mark">MK</span><span><b>Maxwell King</b><small>Portfolio</small></span></a>',
        '  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="rail">',
        '    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>Menu',
        '  </button>',
        '</header>',
        '',
        '<div class="shell">',
        '<nav class="rail" id="rail" aria-label="Site menu">',
        f'  <a class="brand" href="{home}#about"><span class="mark">MK</span><span><b>Maxwell King</b><small>USF · InfoSec</small></span></a>',
        '',
        '  <div class="rail-label">Portfolio</div>',
        '  <ul>',
        *[top_link(k, label) for k, label in PORTFOLIO],
        '  </ul>',
        '',
        '  <div class="rail-label">Coursework</div>',
        '  <ul>',
    ]
    for cid, label in COURSES:
        is_cur = cid == cur_course
        open_attr = ' open' if is_cur else ''
        cur_attr = ' aria-current="location"' if is_cur else ''
        lines.append('    <li class="course-group">')
        lines.append(f'      <a href="{home}#{cid}"{cur_attr}>{icon(cid)}{label}</a>')
        lines.append(f'      <details{open_attr}>')
        lines.append(f'        <summary aria-label="Show {label} assignments"></summary>')
        lines.append('        <ul class="sub">')
        for href, title in courses[cid]:
            here = ' aria-current="page"' if href == cur_page else ''
            lines.append(f'          <li><a href="{prefix}{href}"{here}>{title}</a></li>')
        lines.append('        </ul>')
        lines.append('      </details>')
        lines.append('    </li>')
    lines += [
        '  </ul>',
        '',
        '  <div class="rail-label">Get in touch</div>',
        '  <ul>',
        *[top_link(k, label) for k, label in CONTACT],
        '  </ul>',
        '</nav>',
    ]
    return '\n'.join(lines)


def head_html(prefix):
    return (f'<link href="{prefix}assets/site-nav.css" rel="stylesheet" type="text/css" />\n'
            '<script>document.documentElement.classList.add("js");</script>')


def crumbs_html(prefix, cid, full_name):
    return ('<nav class="crumbs" aria-label="Breadcrumb">'
            f'<a href="{prefix}index.html">Portfolio</a><span class="sep" aria-hidden="true">/</span>'
            f'<a href="{prefix}index.html#{cid}">{full_name}</a></nav>')


def region(name, body):
    return f'<!-- {name}:start -->\n{body}\n<!-- {name}:end -->'


def set_region(text, name, body, where):
    pat = re.compile(rf'<!-- {re.escape(name)}:start -->.*?<!-- {re.escape(name)}:end -->', re.S)
    if pat.search(text):
        return pat.sub(lambda _: region(name, body), text, count=1)
    return where(text, region(name, body))


def missing(name):
    def fail(text, block):
        raise ValueError(f'no {name} markers')
    return fail


def insert_once(text, anchor, new, before=True):
    if text.count(anchor) != 1:
        raise ValueError(f'expected one "{anchor.strip()}"')
    return text.replace(anchor, (new + '\n' + anchor) if before else (anchor + new + '\n'))


def build_page(rel, text, courses, full_names):
    prefix, cid, _ = page_context(rel, courses)
    is_index = rel == 'index.html'
    if not is_index and '<!-- site-nav:start -->' not in text:
        # one-time conversion of an assignment page
        back = re.compile(r'\n[ \t]*<a class="back" href="' + re.escape(prefix) + r'index\.html">&larr; Portfolio</a>\n[ \t]*<div class="byline">[^<]*</div>\n')
        if len(back.findall(text)) != 1:
            raise ValueError('expected one "← Portfolio" link followed by the course label')
        text = back.sub(lambda _: '\n' + region('site-nav:crumbs', crumbs_html(prefix, cid, full_names[cid])) + '\n', text)
        text = insert_once(text, '<body>\n', region('site-nav', '') + '\n<main class="content">', before=False)
        text = insert_once(text, '</body>', '</main>\n</div>\n' + region('site-nav:script', ''))
    text = set_region(text, 'site-nav-head', head_html(prefix), lambda t, r: insert_once(t, '</head>', r))
    text = set_region(text, 'site-nav', nav_html(rel, courses), missing('site-nav'))
    text = set_region(text, 'site-nav:script', f'<script src="{prefix}assets/site-nav.js"></script>',
                      lambda t, r: insert_once(t, '</body>', r))
    if not is_index:
        text = set_region(text, 'site-nav:crumbs', crumbs_html(prefix, cid, full_names[cid]), missing('site-nav:crumbs'))
    return text


def read(path):
    # newline='' keeps each file's line endings exactly as they are (no CRLF rewrite on Windows)
    with open(path, encoding='utf-8', newline='') as f:
        return f.read()


def write(path, text):
    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(text)


def main():
    index_html = read(INDEX)
    courses, full_names = read_courses(index_html)
    pages = ['index.html'] + [href for items in courses.values() for href, _ in items]
    absent = [rel for rel in pages if not (ROOT / rel).exists()]
    if absent:
        sys.exit('index.html links to pages that do not exist (nothing was changed):\n  ' + '\n  '.join(absent))
    # build every page first; write only if all of them succeed
    updates = {}
    for rel in pages:
        path = ROOT / rel
        old = read(path)
        try:
            new = build_page(rel, old, courses, full_names)
        except ValueError as e:
            sys.exit(f'{rel}: {e} (nothing was changed)')
        if new != old:
            updates[path] = new
    changed = []
    for path, new in updates.items():
        write(path, new)
        changed.append(path.relative_to(ROOT).as_posix())
    print(f'{len(pages)} pages checked, {len(changed)} updated')
    for rel in changed:
        print('  updated', rel)


if __name__ == '__main__':
    main()
