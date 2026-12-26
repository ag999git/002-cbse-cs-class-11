"""The page "QR codes, section by section" (book/qr/index.md, address .../qr/): every QR code printed in the book,
under the label printed beneath it, with a link to the page it opens. For readers who open the pages without a phone.

Made from qr/register.md (the same table that makes the codes) and from the printed chapters: a code is listed only
if its {qr:ID} is in the final markdown of the book (Chapters 1-20 v51, 21 v3, 22 v2, 23 v3, the appendices).
Run:  py -3.10 tools/qr_index_page.py
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
BOOK = ROOT / "book"
PROJ = ROOT.parents[1] / "01-all-chapters-of-cbse-11"
SITE = "ag999git.github.io/002-cbse-cs-class-11"

SOURCES = sorted(PROJ.glob("ch[01]*/ch*-v51.md")) + sorted(PROJ.glob("ch20*/ch*-v51.md")) + [
    PROJ / "ch21-practical-file" / "ch21-practical-file-v3.md",
    PROJ / "ch22-project-guide" / "ch22-project-guide-v2.md",
    PROJ / "ch23-viva-question-bank" / "ch23-viva-question-bank-v3.md",
    PROJ / "back-matter" / "get-python-ready-v1.md",
    PROJ / "back-matter" / "model-paper-1-v2.md",
]


def register():
    rows = []
    for ln in (ROOT / "qr" / "register.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| (\d{4}) \|", ln)
        if m:
            c = [x.strip() for x in ln.strip().strip("|").split("|")]
            rows.append(dict(id=c[0], kind=c[1], name=c[2], section=c[3], target=c[5]))
    return rows


LATE = ["Summary", "Questions", "Questions with answers", "Glossary", "End"]


def order(r):
    sec = r["section"].split(" (")[0]
    if sec == "Start":
        return (0, (), r["id"])
    m = re.fullmatch(r"(\d+)\.(\d+)", sec)
    if m:
        return (1, (int(m.group(1)), int(m.group(2))), r["id"])
    return (2, (LATE.index(sec) if sec in LATE else 99,), r["id"])


def chapter_title(cid):
    if cid == "24":
        return "Appendix C: Model paper 1"
    for d in list(BOOK.glob("unit-*/0*")) + list(BOOK.glob("practical/0*")):
        if d.name.startswith(f"0{cid}-"):
            t = re.search(r"^# (.+)$", (d / "index.md").read_text(encoding="utf-8"), re.M).group(1)
            return t.replace(": online", "").replace("Chapter 22 Project Guide", "Chapter 22: Project Guide") \
                    .replace("Chapter 23 Viva Question Bank", "Chapter 23: Viva Question Bank") \
                    .replace("Practical File", "Chapter 21: Practical File")
    raise SystemExit(f"no chapter folder for {cid}")


def main():
    sources = list(dict.fromkeys(SOURCES))
    printed = set()
    for f in sources:
        assert f.exists(), f
        printed |= set(re.findall(r"\{qr:(\d{4})\}", f.read_text(encoding="utf-8")))
    rows = [r for r in register() if r["id"] in printed]
    assert {r["id"] for r in rows} == printed, printed - {r["id"] for r in rows}
    ex = next(r["id"] for r in rows if r["name"] == "More on 12.4")
    out = ["# QR codes, section by section", "",
           "Every QR code in the book opens a page of this site. **Without a phone?** You can open the same pages here, "
           "on any computer or laptop: find the chapter, then the label printed under the code (for example "
           "*More on 12.4*), and click it.", "",
           f"The address of this page, as printed in the book: **{SITE}/qr**. Each code also has a short address "
           f"of its own: {SITE}/q/ followed by the four digits in the first column (the code labelled *More on 12.4* "
           f"is {SITE}/q/{ex}).", ""]
    seen = 0
    for cid in sorted({r["id"][:2] for r in rows}):
        out += [f"## {chapter_title(cid)}", "", "| Code | Label printed under the code | Opens |", "|---|---|---|"]
        for r in sorted([r for r in rows if r["id"][:2] == cid], key=order):
            tgt = BOOK / r["target"]
            assert tgt.exists(), r
            title = re.search(r"^# (.+)$", tgt.read_text(encoding="utf-8"), re.M)
            title = title.group(1).strip() if title else r["name"]
            out.append(f"| {r['id']} | **{r['name']}** ({r['kind'].lower()}) | [{title}](../{r['target']}) |")
            seen += 1
        out.append("")
    out += [f"{seen} codes in all.", ""]
    (BOOK / "qr").mkdir(exist_ok=True)
    (BOOK / "qr" / "index.md").write_text("\n".join(out), encoding="utf-8")
    print(len(sources), "printed files;", seen, "codes listed")


if __name__ == "__main__":
    main()
