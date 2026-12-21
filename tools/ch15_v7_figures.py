"""Chapter 15, the website update for book v7 (online plan ch15-online-plan-v6-1.md, O-B, 21 Dec 2026):
  - W2 (a record read in two steps, 15.8) in colour, as the "Online for 15.8" paragraph promises ("read in two steps as
    in the figure above"): the printed drawing of the chapter's tools/figures_new_v5_2.py, drawn again with the same
    values and a colour palette: keys in blue, the record (a tuple) in green, the path of marks[103][1] in orange;
  - W1 (the counting pattern, 15.9), W3 (what update(), setdefault() and get() give back, 15.4) and W4 (dictionary,
    list or tuple?, 15.10): the printed line drawings, copied for the section pages.
Every value is asserted by the printed figures' own code (it runs the Python it draws).
Run from the repository root:  py -3.12 tools/ch15_v7_figures.py"""
import importlib.util
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / 'book' / 'assets' / 'images' / 'ch15'
CHAP = ROOT.parents[1] / '01-all-chapters-of-cbse-11' / 'ch15-dictionaries'
spec = importlib.util.spec_from_file_location('fig15', CHAP / 'tools' / 'figures_new_v5_2.py')
FIG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FIG)

if __name__ == '__main__':
    IMG.mkdir(parents=True, exist_ok=True)
    FIG.IMG = IMG
    FIG.KEY, FIG.VAL = '#BDD7EE', '#C9E7B8'      # keys blue, values (the records) green
    FIG.record()
    (IMG / 'c15-record-v5-2.png').replace(IMG / 'c15-col-record.png')
    (IMG / 'c15-record-v5-2-grey.png').unlink(missing_ok=True)
    print('  -> c15-col-record.png')
    for name in ('c15-count-flow-v5-2.png', 'c15-gives-back-v5-2.png', 'c15-choose-v5-2.png'):
        shutil.copy(CHAP / 'images' / name, IMG / name)
        print('copied', name)
