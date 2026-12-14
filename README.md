# Vladimir Garanin · Machine learning

[Русская версия](https://mahan1341.github.io/) · [English portfolio](https://mahan1341.github.io/en/)

Ten projects in applied machine learning, natural language processing and computer vision, plus four contributions to Objectionary.

The [UCI Online Retail case study](https://mahan1341.github.io/retail-spend-forecast/) lives in its [own repository](https://github.com/Mahan1341/retail-spend-forecast). The Ozon E-CUP entry links to the public competition brief. It contains no competition code, predictions or data.

## Editing the site

- Edit the project summaries and results in `projects.json`. A vertical bar separates the Russian and English text. Chart widths are fractions of the displayed scale.
- Edit the shared page templates in `build.py` and the schematic illustrations in `illustrations.py`. The drawings illustrate the topics and are separate from the reported measurements.
- The stylesheet, language-aware filters, project selector and site icon live in `docs/style.css`, `docs/app.js` and `docs/mark.svg`.

Run from the root of this repository with Python 3.10 or later.

```bash
python build.py
python check.py
python -m http.server 8000 --directory docs --bind 127.0.0.1
```

Open [the local homepage](http://127.0.0.1:8000/). The separate retail study is served under `/retail-spend-forecast/` on GitHub Pages. Commit the regenerated pages alongside the source files. Pages publishes the `docs` directory on `main`.
