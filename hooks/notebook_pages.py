"""Keep Jupyter notebooks as documentation pages when mkdocs-static-i18n is on.

mkdocs-jupyter marks .ipynb files as documentation pages in on_files by wrapping
them in its NotebookFile class. mkdocs-static-i18n runs its on_files last
(priority -100) and rebuilds every file as a plain mkdocs File, which drops that
wrapper. The notebook then counts as a static file and its raw JSON is copied to
<page>/index.html instead of a rendered page.

This hook runs after i18n and marks .ipynb files as documentation pages again.
The i18n file objects are kept as they are, so the language-specific destination
paths (/en/...) that i18n computed stay intact; mkdocs-jupyter then renders them
in on_pre_page as usual.
"""

from mkdocs.plugins import event_priority


def _is_page():
    return True


@event_priority(-200)  # after mkdocs-static-i18n's on_files (-100)
def on_files(files, config):
    for file in files:
        if str(file.src_uri).endswith(".ipynb"):
            file.is_documentation_page = _is_page
    return files
