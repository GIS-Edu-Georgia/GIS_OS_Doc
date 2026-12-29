"""Static checks for PyQGIS scripts. The script is only read and parsed, never executed.

No QGIS imports here: the plugin passes what it knows about the running QGIS
(``classes`` and ``algorithms``), so the module can be tested with plain Python.
"""
import ast
import builtins
import difflib
import io
import re
import tokenize
import warnings
from collections import namedtuple

Finding = namedtuple('Finding', 'line level message advice')
ERROR, WARNING, INFO = 'error', 'warning', 'info'

# names the QGIS Python Console (or Jupyter: get_ipython) provides without an import
CONSOLE_NAMES = {'iface', 'qgis', 'processing', 'get_ipython', '__file__', '__name__', '__doc__'}
QVARIANT = {'int': 'Int', 'integer': 'Int', 'string': 'String', 'str': 'String', 'double': 'Double',
            'float': 'Double', 'bool': 'Bool', 'date': 'Date', 'datetime': 'DateTime'}


def check(source, lang='en', classes=None, algorithms=None):
    """Return a list of Finding, sorted by line.

    classes: {name: class} of the qgis modules; algorithms: {id: set of parameter names}.
    """
    t = (lambda ka, en: ka) if lang == 'ka' else (lambda ka, en: en)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            tree = ast.parse(source)
    except SyntaxError as error:
        return [_syntax(error, t)] + _paths(source, t)
    found = []
    found += _names(tree, classes or {}, t)
    found += _qvariant(tree, t)
    found += _layers(tree, t)
    found += _editing(tree, t)
    found += _processing(tree, algorithms or {}, t)
    found += _attributes(tree, classes or {}, t)
    found += _style(tree, t)
    found += _paths(source, t)
    return sorted(set(found), key=lambda f: (f.line, f.message))


def _close(word, options):
    match = difflib.get_close_matches(word, list(options), n=1, cutoff=0.75)
    return match[0] if match else None


def _syntax(error, t):
    message = error.msg or 'syntax error'
    hints = [
        ('unterminated', t('სტრიქონი არ არის დახურული: შეამოწმე ბრჭყალები ამ სტრიქონში.',
                           'A string is not closed: check the quotes on this line.')),
        ('was never closed', t('ფრჩხილი გახსნილია და არ იხურება.', 'A bracket is opened and never closed.')),
        ('unmatched', t('ზედმეტი დამხურავი ფრჩხილია.', 'There is an extra closing bracket.')),
        ("expected ':'", t('`if`, `for`, `def`, `class` სტრიქონის ბოლოს საჭიროა `:`.',
                           'A line with `if`, `for`, `def` or `class` must end with `:`.')),
        ('indent', t('შეწევა არასწორია. ერთ ბლოკში ერთნაირად გამოიყენე 4 ჰარი, ტაბების გარეშე.',
                     'Wrong indentation. Use 4 spaces consistently, no tabs.')),
        ('print', t('Python 3-ში `print` ფუნქციაა: `print(...)`.', 'In Python 3 `print` is a function: `print(...)`.')),
        ('comma', t('სავარაუდოდ მძიმე აკლია ან ბრჭყალია ზედმეტი.', 'Probably a missing comma or a stray quote.')),
        ('==', t('შედარებისთვის გამოიყენე `==`, არა `=`.', 'Use `==` to compare, not `=`.')),
    ]
    advice = next((hint for key, hint in hints if key in message),
                  t('შეამოწმე ეს და წინა სტრიქონი: ბრჭყალები, ფრჩხილები, მძიმეები.',
                    'Check this line and the one above: quotes, brackets, commas.'))
    advice += t(' გამოსწორების შემდეგ თავიდან შეამოწმე: Python პირველ სინტაქსურ შეცდომაზე ჩერდება.',
                ' Check again after the fix: Python stops at the first syntax error.')
    return Finding(error.lineno or 1, ERROR, f'{type(error).__name__}: {message}', advice)


def _bound_names(tree):
    bound, star = set(), False
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, (ast.Store, ast.Del)):
            bound.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            bound.add(node.name)
        elif isinstance(node, ast.arg):
            bound.add(node.arg)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                if alias.name == '*':
                    star = True
                else:
                    bound.add(alias.asname or alias.name.split('.')[0])
        elif isinstance(node, ast.ExceptHandler) and node.name:
            bound.add(node.name)
        elif isinstance(node, (ast.Global, ast.Nonlocal)):
            bound.update(node.names)
        elif isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
            bound.add(node.name)
        elif isinstance(node, ast.MatchMapping) and node.rest:
            bound.add(node.rest)
    return bound, star


def _names(tree, classes, t):
    bound, star = _bound_names(tree)
    known = bound | set(dir(builtins)) | CONSOLE_NAMES
    found, seen = [], set()
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load)):
            continue
        name = node.id
        if name in known or name in seen:
            continue
        seen.add(name)
        if name in classes or re.match(r'Q[A-Z]|Qgs', name) and not classes:
            if not star:
                found.append(Finding(node.lineno, INFO, t(f'`{name}` იმპორტის გარეშეა', f'`{name}` is not imported'),
                             t('Python Console-ში იმუშავებს, დანამატსა და ცალკე სკრიპტში კი საჭიროა `from qgis... import`.',
                               'Works in the Python Console, but a plugin or standalone script needs `from qgis... import`.')))
            continue
        if star and name in classes:
            continue
        guess = _close(name, known | set(classes))
        advice = (t(f'ხომ არ გინდოდა `{guess}`?', f'Did you mean `{guess}`?') if guess else
                  t('განსაზღვრე გამოყენებამდე, ან დაამატე import. ტექსტი ხომ არ უნდა იყოს ბრჭყალებში?',
                    'Define it before use or add an import. Should it be a quoted string?'))
        found.append(Finding(node.lineno, ERROR, t(f'`{name}` არსად არის განსაზღვრული (NameError)',
                                                   f'`{name}` is never defined (NameError)'), advice))
    return found


def _qvariant(tree, t):
    found = []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)
                and node.value.id == 'QVariant' and node.attr in QVARIANT):
            found.append(Finding(node.lineno, ERROR, f'`QVariant.{node.attr}` (AttributeError)',
                                 t(f'სწორია `QVariant.{QVARIANT[node.attr]}`: დიდი ასოთი.',
                                   f'Use `QVariant.{QVARIANT[node.attr]}`: it starts with a capital letter.')))
    return found


def _call_name(node):
    if isinstance(node, ast.Call):
        func = node.func
        return func.attr if isinstance(func, ast.Attribute) else getattr(func, 'id', None)
    return None


def _layers(tree, t):
    found, created, validated = [], {}, set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Subscript) and _call_name(node.value) == 'mapLayersByName':
            found.append(Finding(node.lineno, WARNING,
                                 t('`mapLayersByName(...)[...]` შემოწმების გარეშე', '`mapLayersByName(...)[...]` without a check'),
                                 t('თუ ასეთი შრე არ არის, იქნება IndexError. ჯერ სია შეინახე და შეამოწმე `if not layers:`.',
                                   'If there is no such layer you get IndexError. Store the list and test `if not layers:` first.')))
        if (isinstance(node, ast.Assign) and _call_name(node.value) in ('QgsVectorLayer', 'QgsRasterLayer')
                and isinstance(node.targets[0], ast.Name)):
            uri = node.value.args[0] if node.value.args else None
            memory = len(node.value.args) > 2 and getattr(node.value.args[2], 'value', None) == 'memory'
            if not (uri is None or memory):
                created[node.targets[0].id] = node.lineno
        if isinstance(node, ast.Attribute) and node.attr == 'isValid' and isinstance(node.value, ast.Name):
            validated.add(node.value.id)
    for name, line in created.items():
        if name not in validated:
            found.append(Finding(line, WARNING, t(f'`{name}` შრე არ მოწმდება `isValid()`-ით',
                                                  f'layer `{name}` is not checked with `isValid()`'),
                                 t(f'არასწორი ბილიკი შეცდომას არ აგდებს. დაამატე: `if not {name}.isValid(): raise RuntimeError(...)`.',
                                   f'A wrong path raises no error. Add: `if not {name}.isValid(): raise RuntimeError(...)`.')))
    return found


def _editing(tree, t):
    calls = [(n.lineno, _call_name(n)) for n in ast.walk(tree) if isinstance(n, ast.Call)]
    names = {name for _, name in calls}
    starts = [line for line, name in calls if name == 'startEditing']
    if starts and not names & {'commitChanges', 'rollBack'}:
        return [Finding(min(starts), WARNING, t('`startEditing()` არის, `commitChanges()` არა',
                                                '`startEditing()` without `commitChanges()`'),
                        t('ცვლილებები არ შეინახება. ბოლოს გამოიძახე `commitChanges()` (ან `rollBack()`), ან გამოიყენე `with edit(layer):`.',
                          'Changes will not be saved. Call `commitChanges()` (or `rollBack()`), or use `with edit(layer):`.'))]
    return []


def _processing(tree, algorithms, t):
    found = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr in ('run', 'runAndLoadResults')
                and isinstance(node.func.value, ast.Name) and node.func.value.id == 'processing'
                and node.args):
            continue
        first = node.args[0]
        if not (isinstance(first, ast.Constant) and isinstance(first.value, str)):
            continue
        params = node.args[1] if len(node.args) > 1 else None
        keys = {k.value: k.lineno for k in params.keys
                if isinstance(k, ast.Constant) and isinstance(k.value, str)} if isinstance(params, ast.Dict) else {}
        if algorithms and first.value not in algorithms:
            guess = _close(first.value, algorithms)
            found.append(Finding(node.lineno, ERROR, t(f'ალგორითმი `{first.value}` არ არსებობს',
                                                       f'algorithm `{first.value}` does not exist'),
                                 t(f'ხომ არ გინდოდა `{guess}`?', f'Did you mean `{guess}`?') if guess else
                                 t('ნახე Processing Toolbox-ში: კურსორის მიტანისას ჩანს id.',
                                   'Look in the Processing Toolbox: hovering shows the id.')))
            continue
        allowed = algorithms.get(first.value)
        for key, line in keys.items():
            if allowed and key not in allowed:
                guess = _close(key, allowed) or _close(key.upper(), allowed)
                found.append(Finding(line, ERROR, t(f'`{first.value}`-ს პარამეტრი `{key}` არ აქვს',
                                                    f'`{first.value}` has no parameter `{key}`'),
                                     t(f'ხომ არ გინდოდა `{guess}`? ' if guess else '', f'Did you mean `{guess}`? ' if guess else '')
                                     + t('პარამეტრები: ', 'Parameters: ') + ', '.join(sorted(allowed))))
        if keys and 'OUTPUT' not in keys and allowed and 'OUTPUT' in allowed:
            found.append(Finding(node.lineno, WARNING, t('`OUTPUT` არ არის მითითებული', '`OUTPUT` is not given'),
                                 t("მაგ. `'OUTPUT': 'memory:'` ან ფაილის ბილიკი.", "For example `'OUTPUT': 'memory:'` or a file path.")))
    return found


def _attributes(tree, classes, t):
    """Misspelled methods on qgis classes and on variables whose class is obvious."""
    types, typed = {}, set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            value, kind = node.value, None
            if isinstance(value, ast.Call):
                func = value.func
                if isinstance(func, ast.Name) and func.id in classes:
                    kind = func.id
                elif (isinstance(func, ast.Attribute) and func.attr == 'instance'
                      and isinstance(func.value, ast.Name) and func.value.id in classes):
                    kind = func.value.id
            types.setdefault(node.targets[0].id, set()).add(kind)
            typed.add(node.targets[0])
    # a name also bound any other way (loop, argument, `with`) has no obvious class
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store) and node not in typed:
            types.setdefault(node.id, set()).add(None)
        elif isinstance(node, ast.arg):
            types.setdefault(node.arg, set()).add(None)
    found = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name)):
            continue
        name = node.value.id
        if name == 'QVariant' and node.attr in QVARIANT:   # reported by _qvariant
            continue
        if name in classes:
            kind = name
        else:
            options = types.get(name, set())
            kind = next(iter(options)) if len(options) == 1 else None
        if kind and isinstance(classes[kind], type) and not hasattr(classes[kind], node.attr):
            guess = _close(node.attr, dir(classes[kind]))
            found.append(Finding(node.lineno, ERROR, t(f'`{kind}`-ს არ აქვს `{node.attr}` (AttributeError)',
                                                       f'`{kind}` has no `{node.attr}` (AttributeError)'),
                                 t(f'ხომ არ გინდოდა `{guess}`?', f'Did you mean `{guess}`?') if guess else
                                 t('შეამოწმე PyQGIS API დოკუმენტაციაში.', 'Check the PyQGIS API documentation.')))
    return found


def _style(tree, t):
    found = []
    for node in ast.walk(tree):
        if isinstance(node, ast.ExceptHandler) and node.type is None:
            found.append(Finding(node.lineno, INFO, t('`except:` ტიპის გარეშე', 'bare `except:`'),
                                 t('მალავს ყველა შეცდომას. მიუთითე ტიპი, მაგ. `except ValueError as e:`.',
                                   'Hides every error. Name the type, e.g. `except ValueError as e:`.')))
        if isinstance(node, ast.Compare) and any(
                isinstance(op, (ast.Eq, ast.NotEq)) and isinstance(c, ast.Constant) and c.value is None
                for op, c in zip(node.ops, node.comparators)):
            found.append(Finding(node.lineno, INFO, t('`== None` შედარება', '`== None` comparison'),
                                 t('გამოიყენე `is None` / `is not None`.', 'Use `is None` / `is not None`.')))
        if isinstance(node, ast.Call) and _call_name(node) == 'QgsCoordinateReferenceSystem' and node.args:
            value = getattr(node.args[0], 'value', None)
            if isinstance(value, str) and re.match(r'(?i)^\s*(epsg)?[\s_-]*\d{4,6}\s*$', value) and not re.match(r'^EPSG:\d+$', value):
                good = "'EPSG:" + re.search(r'\d{4,6}', value).group() + "'"
                found.append(Finding(node.lineno, ERROR, t(f'CRS `{value}` არასწორი ფორმატია', f'CRS `{value}` has a wrong format'),
                                     t(f'დაწერე `{good}`.', f'Write `{good}`.')))
    return found


def _paths(source, t):
    found = []
    try:
        tokens = list(tokenize.generate_tokens(io.StringIO(source).readline))
    except (tokenize.TokenError, SyntaxError):
        return found
    for token in tokens:
        if token.type != tokenize.STRING:
            continue
        prefix = re.match(r'[A-Za-z]*', token.string).group().lower()
        if 'r' not in prefix and re.search(r'^[A-Za-z]*["\']+[A-Za-z]:\\(?!\\)', token.string):
            found.append(Finding(token.start[0], WARNING, t('Windows-ის ბილიკი `\\`-ით', 'Windows path with `\\`'),
                                 t("`\\t`, `\\n` სპეცსიმბოლოებად იკითხება. დაწერე `r'C:\\...'` ან გამოიყენე `/`.",
                                   "`\\t`, `\\n` are read as special characters. Write `r'C:\\...'` or use `/`.")))
    return found
