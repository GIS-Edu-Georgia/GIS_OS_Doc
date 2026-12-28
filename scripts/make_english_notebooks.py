"""ქართული notebook-ებიდან ინგლისური ვერსიების (.en.ipynb) აწყობა.

თითო notebook-ისთვის ``notebook_en/<name>.py`` შეიცავს:
    MD   = {უჯრის ნომერი: ინგლისური markdown}
    CODE = {უჯრის ნომერი: [(ქართული ფრაგმენტი, ინგლისური), ...]}
    KEEP = ქართული მნიშვნელობები, რომლებიც მონაცემია (სახელები, გზის ნომრები) და კოდში რჩება

გაშვება:  python3 scripts/make_english_notebooks.py [name ...]
შემდეგ:   jupyter nbconvert --to notebook --execute --inplace <name>.en.ipynb
"""
import json
import re
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FOLDER = HERE.parent / 'docs/Programming/PyQGIS/PyQGIS_topics/jupyter'
GEORGIAN = re.compile('[ა-ჰ]+')

# ყველა notebook-ში განმეორებადი კომენტარები
COMMON = [
    ('# მხოლოდ Google Colab-ისთვის (სხვაგან ეს უჯრა არაფერს აკეთებს): QGIS-ის დაყენება.',
     '# Google Colab only (elsewhere this cell does nothing): install QGIS.'),
    ('# პირველ გაშვებას რამდენიმე წუთი სჭირდება და სესია თავიდან ჩაიტვირთება;',
     '# The first run takes a few minutes and restarts the session;'),
    ('# ამის შემდეგ notebook გაუშვი ზემოდან ხელახლა.', '# afterwards run the notebook again from the top.'),
    ('# QGIS-ის შიგნით QgsApplication უკვე არსებობს, ცალკე Jupyter-ში კი ჩვენ ვქმნით',
     '# Inside QGIS a QgsApplication already exists; in standalone Jupyter we create one'),
    ('# ფანჯრის გარეშე', '# no window'),
    ('# რეპოზიტორიის ასლში (მაგ. Binder) ფაილი უკვე გვაქვს', '# a repository copy (e.g. Binder) already has the file'),
    ('"""processing ალგორითმის გაშვება დროებითი (memory) შედეგით."""',
     '"""Run a processing algorithm with a temporary (memory) output."""'),
    ('# მხოლოდ Jupyter-ში არსებობს', '# exists only in Jupyter'),
    ("# QGIS-ის Notebook plugin ან კონსოლი", '# QGIS Notebook plugin or console'),
    ("print('რუკა შენახულია:', path)", "print('Map saved:', path)"),
    ("print('შენახულია:', name)", "print('Saved:', name)"),
    ('# QGIS-ში გაშვებისას შედეგი პროექტშიც დავამატოთ', '# when run inside QGIS, also add the result to the project'),
]


def build(name):
    spec = runpy.run_path(str(HERE / 'notebook_en' / f'{name}.py'))
    md, code, keep = spec['MD'], spec.get('CODE', {}), spec.get('KEEP', set())
    notebook = json.loads((FOLDER / f'{name}.ipynb').read_text(encoding='utf-8'))
    problems = []
    for index, cell in enumerate(notebook['cells']):
        source = ''.join(cell['source'])
        if cell['cell_type'] == 'markdown':
            if index not in md:
                problems.append(f'{index}: markdown cell without translation')
                continue
            source = md[index].strip('\n')
        else:
            for old, new in code.get(index, []):
                if old not in source:
                    problems.append(f'{index}: not found: {old!r}')
                source = source.replace(old, new)
            for old, new in COMMON:
                source = source.replace(old, new)
            cell.update(execution_count=None, outputs=[])
        for line in source.splitlines():
            left = [w for w in GEORGIAN.findall(line) if not any(w in k for k in keep)]
            if left:
                problems.append(f'{index}: {line.strip()}')
        cell['source'] = source.splitlines(keepends=True)
    notebook['metadata'].pop('widgets', None)
    if problems:
        print(name, '\n  ' + '\n  '.join(problems))
        return False
    (FOLDER / f'{name}.en.ipynb').write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + '\n',
                                             encoding='utf-8')
    print(name, 'ok')
    return True


if __name__ == '__main__':
    names = sys.argv[1:] or sorted(p.stem for p in (HERE / 'notebook_en').glob('*.py'))
    sys.exit(0 if all([build(n) for n in names]) else 1)
