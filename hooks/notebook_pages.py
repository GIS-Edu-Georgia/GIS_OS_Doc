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

A notebook without its own translation (no name.en.ipynb) falls back to the
default-language file. i18n does not treat it as a page at that point, so it
keeps the default destination path: the /en/ build would then overwrite the
Georgian page and leave /en/... as a 404. Such files are moved under /en/ here.
The language switcher of an English notebook page is pointed back to the
Georgian page, which i18n cannot work out for notebooks on its own.
"""

import os

from mkdocs.plugins import event_priority


# default-language notebooks by URL, filled during the first (default) build
_default_pages = {}


def _is_page():
    return True


@event_priority(-200)  # after mkdocs-static-i18n's on_files (-100)
def on_files(files, config):
    i18n = config["plugins"]["i18n"]
    language = i18n.current_language
    for file in files:
        if str(file.src_uri).endswith(".ipynb"):
            file.is_documentation_page = _is_page
            if language != i18n.default_language and not file.dest_uri.startswith(f"{language}/"):
                file.dest_uri = f"{language}/{file.dest_uri}"
                # url is cached from the old destination; abs_dest_path is set explicitly
                file.__dict__.pop("url", None)
                file.abs_dest_path = os.path.normpath(os.path.join(config["site_dir"], file.dest_uri))
            if language == i18n.default_language:
                _default_pages[file.url] = file
            else:
                original = _default_pages.get(file.url.removeprefix(f"{language}/"))
                if original is not None:
                    file.alternates = {i18n.default_language: original, language: file}
    return files


def on_page_content(html, page, **kwargs):
    """Leave notebook diagrams to nbconvert's own Mermaid script.

    Material also claims every ``.mermaid`` element: it replaced the notebook's <pre> with an empty box
    before nbconvert could draw it, and its Mermaid cannot load next to require.js (widget maps).
    """
    if page.file.src_uri.endswith(".ipynb"):
        html = html.replace('<pre class="mermaid">', '<pre class="nb-mermaid">')
        html = html.replace(".jp-Mermaid > pre.mermaid", ".jp-Mermaid > pre.nb-mermaid")
    return html
