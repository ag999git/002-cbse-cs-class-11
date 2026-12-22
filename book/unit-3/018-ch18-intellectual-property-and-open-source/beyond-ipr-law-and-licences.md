# Beyond the syllabus: the law in more detail, other licences, digital property

*Chapter 18 · further study, sections 18.2–18.6. For readers who want to know more: what the Copyright Act allows and punishes, the MIT, BSD and LGPL licences, how makers protect their own software, and a short program in which Python reads licences*

Nothing on this page is asked in the Class XI exam.

## The Copyright Act, 1957: four more sections

- **Fair dealing (section 52).** Some uses are not infringement: "a fair dealing with any work, not being a computer programme, for the purposes of" "private or personal use, including research", "criticism or review, whether of that work or of any other work", and "the reporting of current events and current affairs". Note the words "not being a computer programme": fair dealing does not cover copying software.
- **The author's special rights (section 57).** Even after selling the copyright, the author keeps the right "to claim authorship of the work", and to stop a distortion that harms the author's honour or reputation. Passing someone's work off as your own runs against this right.
- **Infringement is an offence (section 63).** "Any person who knowingly infringes or abets the infringement of" a copyright can be punished with prison from six months to three years and a fine from fifty thousand to two lakh rupees.
- **Police powers (section 64).** A police officer "not below the rank of a sub-inspector" may seize infringing copies without a warrant.

**Plagiarism and the law.** The Act punishes knowing **infringement**; it does not name plagiarism as an offence. Plagiarism of a work you were allowed to use is a matter of honesty and of school, university and workplace rules, which treat it seriously; when it also copies a work without permission, it is infringement too. The book's Q9 gives the exam answer in these terms: plagiarism takes away the author's right to be named (section 57), and copying without permission, done knowingly, is the offence of section 63.

## Three more open-source licences

| Licence | Kind | What it asks |
|---|---|---|
| **MIT** | Permissive | Anyone may use, copy, change and sell the software, "free of charge"; the copyright notice and the licence text must be kept in all copies |
| **BSD** (2-clause) | Permissive | Copies of the source code must keep the copyright notice and conditions; copies of the ready-to-run program must show them in their documentation |
| **LGPL** (Lesser GPL) | A weaker copyleft, for libraries | Changes to the library itself stay under the LGPL; a program that is combined with the library may be shared on other terms, if those terms meet the LGPL's conditions |

Before code under two licences is put together in one program, check that both licences allow it: some combinations are not allowed.

## Digital property and how makers protect it

Everything you own in digital form is your **digital property**: your accounts, your website or blog, your photos and videos, the programs and games you write. Software makers face two common threats: programs that get around a program's licence check so that it can be used without paying, and people who copy a program's source code into their own product. They protect themselves with terms of use that forbid copying, with tools that make the program hard to tamper with, and by sharing source code only with those who need it.

## Python reads licences

Every library you install with pip carries its licence in its details, and Python can read them. This program prints Python's own copyright line and the licences of two libraries: pip (the installer) and requests (a library for fetching web pages).

![Flowchart of the program: print Python's copyright line, then for each library read its details and print its licence](../../assets/images/ch18/c18-col-licence-flow.png){ width="520" }

```python
import sys
from importlib.metadata import metadata        # box 2: Python's tool for a library's details

print(sys.copyright.splitlines()[0])           # box 3: Python's own copyright line
for name in ["pip", "requests"]:               # box 4: each library in the list
    m = metadata(name)                         # box 5: read its details
    lic = m.get("License-Expression") or m.get("License")   # box 6: the licence, in one of two fields
    print(name, "is under the", lic, "licence")             # box 7
```

*Run by Python 3.12.0 on the computer where this page was made:*

```text
Copyright (c) 2001-2023 Python Software Foundation.
pip is under the MIT licence
requests is under the Apache-2.0 licence
```

**Reading the program.** `sys.copyright` is the copyright text of the Python you are running; its first line names the Python Software Foundation. `metadata(name)` reads the details of an installed library; a library states its licence in one of two fields, `License-Expression` (the newer one) or `License`, so the program tries the first and, if it is empty, the second (`or`). pip is under the permissive MIT licence, requests under Apache 2.0. On your computer the libraries may be other versions, and a library you have not installed gives an error: install it with `pip install requests`.

*The sections are quoted from the Copyright Act, 1957 (IP India's PDF); the licences from opensource.org; checked on 7 December 2026.*


---

*Chapter 18 names no company, brand or app; the only software named are open-source projects (Python, Linux, LibreOffice). Every law quoted on this page was checked against its official text on 7 December 2026; this page explains the law for a student and is not legal advice.*
