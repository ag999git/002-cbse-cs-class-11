"""Syllabus markers (Anurag, 3 Dec 2026; sample ch11-syllabus-markers-sample-v1-2.pdf; choices: box banner,
word in the menu, Blue 1, green tag shown).

Every page gets its group from its file name, at build time, so no page generator has to change:
  In syllabus (green)       pages of a chapter folder not named below (section pages, explained, see it, practice ...)
  Sometimes asked (amber)   sometimes-*
  Not in syllabus (blue)    beyond-*, challenge-*, compare-*
  Setup (grey)              get-started/*
The hook (1) sets the page status that Material shows beside the page name in the menu, (2) puts the tag or banner
under the page title, (3) groups the sometimes-asked and further-study pages at the end of each chapter's menu.
A page can override its group with front matter:  syllabus: further   (or syllabus, sometimes, setup, none).
"""
import re

from mkdocs.structure.nav import Section
from mkdocs.structure.pages import Page

SHORT = {
    "syllabus": "In syllabus",
    "sometimes": "Sometimes asked",
    "further": "Not in syllabus · Further study",
    "setup": "Setup",
}
LONG = {
    "syllabus": "",
    "sometimes": "Outside the core of the syllabus, but asked in a few school papers. Read it if time allows.",
    "further": "Not in the CBSE syllabus. For students who want to go further; you can skip this page for the exam.",
    "setup": "Setting up Python for your practical work. Not asked in the theory paper.",
}
NAV_HEAD = {"sometimes": "Sometimes asked", "further": "Further study (not in syllabus)"}


def group_of(src_uri):
    """The group of a page from its path; None for pages without a tag (home, unit and chapter index pages)."""
    parts = src_uri.split("/")
    name = parts[-1]
    if parts[0] == "get-started":
        return "setup"
    if not re.match(r"unit-\d", parts[0]) or len(parts) < 3:
        return None
    if name == "index.md" and len(parts) == 3:
        return None
    if re.match(r"(beyond|challenge|compare)-", name):
        return "further"
    if name.startswith("sometimes-"):
        return "sometimes"
    return "syllabus"


def page_group(page):
    g = page.meta.get("syllabus")
    if g is not None:
        return None if g == "none" else g
    return group_of(page.file.src_uri)


def banner(g):
    long = f'<span class="syl-long">{LONG[g]}</span>' if LONG[g] else ""
    return (f'<div class="syl-banner syl-banner--{g}"><span class="syl-ico"></span>'
            f'<b class="syl-short">{SHORT[g]}</b>{long}</div>')


def on_page_markdown(markdown, page, config, files, **kw):
    g = page_group(page)
    if not g:
        return markdown
    assert g in SHORT, (page.file.src_uri, g)
    page.meta["status"] = g
    m = re.search(r"^# .*$", markdown, flags=re.M)
    if not m:  # no title line: the banner goes first
        return banner(g) + "\n\n" + markdown
    # after the title: the page's first line must stay its "# title" (the menu takes the page name from it)
    return markdown[:m.end()] + "\n\n" + banner(g) + "\n\n" + markdown[m.end():]


def _regroup(section):
    keep, extra = [], {"sometimes": [], "further": []}
    for item in section.children:
        if isinstance(item, Page):
            g = group_of(item.file.src_uri)
            if g in extra:
                extra[g].append(item)
                continue
        keep.append(item)
    for g in ("sometimes", "further"):
        if extra[g]:
            sub = Section(NAV_HEAD[g], extra[g])
            sub.parent = section
            for c in extra[g]:
                c.parent = sub
            keep.append(sub)
    section.children = keep
    for item in section.children:
        if isinstance(item, Section) and item.title not in NAV_HEAD.values():
            _regroup(item)


def on_nav(nav, config, files, **kw):
    for item in nav.items:
        if isinstance(item, Section):
            _regroup(item)
    return nav
