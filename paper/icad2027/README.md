# ICAD 2027 manuscript

IEEE International Conference on AI and Data Analytics (ICAD 2027). IEEE two-column, 6 to 8 pages including references.

| File | What it is |
|---|---|
| `main.tex`, `refs.bib`, `main.pdf` | Manuscript, references and built PDF |
| `figures/overview.svg` | Overview diagram with editable text (`make_overview.py` rebuilds it and the PDF) |
| `make_results.py` | Rebuilds Figs. 2 and 3 and Tables II, III and V from the frozen result files |
| `check_numbers.py` | Recomputes the headline numbers from raw per-item scores and checks the text and the tables separately |

Build: `latexmk -pdf main.tex`. The scripts need `pip install -r requirements.txt`.
Red bracketed text in the manuscript marks what the authors must fill in.
