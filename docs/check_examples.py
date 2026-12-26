#!/usr/bin/env python3
"""Compare the examples and tables in README.md and docs/ with the source.

The script reads source files as text. It imports the standard library only.
It does not check the prose.

Checks on each page:
  - python, json and toml code blocks parse
  - each `from ovos_plugin_manager... import X` names something the module has
  - each `opm.*` string is an entry point group of PluginTypes or PluginConfigTypes
  - a count of entry point groups is the number of members of PluginTypes
  - the index links every page

A comment line `<!-- check: KIND ARGUMENTS -->` checks the table after it:
  groups               each discovery function reads the group of its row, and
                       the template class exists
  legacy               the pairs of DEPRECATED_ENTRYPOINTS
  methods FILE:CLASS   method signatures of CLASS
  functions FILE       function signatures of FILE
  factories FILE ...   the section and the default module of each factory
  settings FILE ...    each key and default that `self.config.get` reads
  handlers FILE:CLASS  the handler and bus message of each `self._on` call
  templates FILE:CLASS the _TEMPLATE_HANDLERS dictionary
  attributes FILE:CLASS  class attributes and their values
  dataclass FILE:CLASS the fields
  typeddict FILE:CLASS the fields, and which fields are required
  implements FILE      each class and the abstract method of its row; in a row
                       with `except`, each method is one that the class has
  source FILE ...      each `code` item is a name or a string of FILE

FILE is relative to ovos_plugin_manager/.

Usage: python3 docs/check_examples.py [PAGE ...]
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "ovos_plugin_manager"

# discovery functions that read the group of another type; the pages state it
OTHER_GROUP = {"triples.find_triples_plugins": "opm.coreference"}


def tree(rel):
    return ast.parse((PKG / rel).read_text(encoding="utf-8"))


def class_node(rel, name):
    for node in tree(rel).body:
        if isinstance(node, ast.ClassDef) and node.name == name:
            return node
    raise LookupError(f"{rel} has no class {name}")


def enum_members(name):
    return {n.targets[0].id: n.value.value for n in class_node("utils/__init__.py", name).body
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant)}


def legacy_groups():
    for node in tree("utils/__init__.py").body:
        if isinstance(node, ast.Assign) and node.targets[0].id == "DEPRECATED_ENTRYPOINTS":
            return ast.literal_eval(node.value)
    raise LookupError("DEPRECATED_ENTRYPOINTS")


GROUP_MEMBERS = enum_members("PluginTypes")
GROUPS = set(GROUP_MEMBERS.values())
CONFIG_GROUPS = set(enum_members("PluginConfigTypes").values())


def module_names(dotted):
    """Names that a module of the package defines or imports, or None."""
    parts = dotted.split(".")[1:]
    path = PKG.joinpath(*parts)
    file = path.with_suffix(".py") if path.with_suffix(".py").is_file() else path / "__init__.py"
    if not file.is_file():
        return None
    names = set()
    for node in ast.walk(ast.parse(file.read_text(encoding="utf-8"))):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names.update(a.asname or a.name for a in node.names)
        elif isinstance(node, ast.Assign):
            names.update(t.id for t in node.targets if isinstance(t, ast.Name))
    if file.name == "__init__.py":
        names.update(p.stem for p in path.glob("*.py"))
    return names


def signature(func, is_method):
    decorators = {getattr(d, "id", getattr(d, "attr", "")) for d in func.decorator_list}
    if decorators & {"property", "classproperty"}:
        return func.name
    args = func.args
    positional = args.posonlyargs + args.args
    defaults = [None] * (len(positional) - len(args.defaults)) + args.defaults
    pairs = list(zip(positional, defaults))
    if is_method and "staticmethod" not in decorators:
        pairs = pairs[1:]

    def render(arg, default):
        return arg.arg if default is None else f"{arg.arg}={ast.unparse(default)}"

    out = [render(a, d) for a, d in pairs]
    if args.vararg:
        out.append("*" + args.vararg.arg)
    elif args.kwonlyargs:
        out.append("*")
    out += [render(a, d) for a, d in zip(args.kwonlyargs, args.kw_defaults)]
    if args.kwarg:
        out.append("**" + args.kwarg.arg)
    return f"{func.name}({', '.join(out)})"


def class_signatures(rel, name):
    classes = {n.name: n for n in tree(rel).body if isinstance(n, ast.ClassDef)}
    found, todo = {}, [name]
    while todo:
        cls = classes[todo.pop(0)]
        for node in cls.body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                found.setdefault(node.name, signature(node, True))
        todo += [b.id for b in cls.bases if isinstance(b, ast.Name) and b.id in classes]
    return set(found.values())


def function_signatures(rel):
    return {signature(n, False) for n in tree(rel).body
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))}


def table_after(lines, i):
    """Data rows of the first table after line i, as lists of cells."""
    rows = []
    for line in lines[i + 1:]:
        if line.startswith("|"):
            rows.append([c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))])
        elif rows:
            break
    return rows[2:]


def code_of(cell):
    return [c.replace("\\|", "|") for c in re.findall(r"`([^`]+)`", cell)]


def first_codes(rows):
    """(first code item of cell 1, first code item of cell 2) of each row."""
    return {(code_of(r[0])[0], code_of(r[1])[0]) for r in rows}


def differ(what, written, real):
    """One error for each item that the table and the source do not share."""
    return ([f"{what}: the table has {i}, the source does not" for i in sorted(written - real, key=str)]
            + [f"{what}: the source has {i}, the table does not" for i in sorted(real - written, key=str)])


def call_name(node):
    return getattr(node.func, "id", getattr(node.func, "attr", ""))


def string(node):
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def dotted_exists(ref):
    module, _, name = ref.rpartition(".")
    names = module_names("ovos_plugin_manager." + module)
    return names is not None and name in names


def group_read(ref):
    """The group that the discovery function `ref` gives to find_plugins."""
    module, _, name = ref.rpartition(".")
    for node in tree(f"{module}.py").body:
        if isinstance(node, ast.FunctionDef) and node.name == name:
            for call in ast.walk(node):
                if isinstance(call, ast.Call) and call_name(call) == "find_plugins":
                    return GROUP_MEMBERS.get(getattr(call.args[0], "attr", None))
    return None


def check_groups(params, rows):
    errors = []
    for row in rows:
        group, function = code_of(row[0])[0], code_of(row[1])[0]
        if group not in GROUPS:
            errors.append(f"unknown group {group}")
        read, expected = group_read(function), OTHER_GROUP.get(function, group)
        if read != expected:
            errors.append(f"{function} reads {read}, the row needs {expected}")
        errors += [f"{group}: {ref} does not exist" for ref in code_of(row[2])
                   if not dotted_exists(ref)]
    return errors


def check_legacy(params, rows):
    return differ("legacy groups", first_codes(rows), set(legacy_groups().items()))


def check_methods(params, rows):
    real = class_signatures(*params[0].split(":"))
    return [f"{params[0]}: no signature {s}" for r in rows for s in code_of(r[0]) if s not in real]


def check_functions(params, rows):
    real = function_signatures(params[0])
    return [f"{params[0]}: no signature {s}" for r in rows for s in code_of(r[0]) if s not in real]


def is_module_get(node):
    return (isinstance(node, ast.Call) and call_name(node) == "get"
            and bool(node.args) and string(node.args[0]) == "module")


def sections_of(node):
    """The configuration keys that `node` reads, without `lang` and the module keys."""
    found = set()
    for n in ast.walk(node):
        if isinstance(n, ast.Call) and call_name(n) == "get_plugin_config" and len(n.args) > 1:
            found.add(string(n.args[1]))
        elif isinstance(n, ast.Call) and call_name(n) == "get" and n.args:
            found.add(string(n.args[0]))
        elif isinstance(n, ast.Subscript):
            found.add(string(n.slice))
        elif isinstance(n, ast.Compare) and isinstance(n.ops[0], ast.In):
            found.add(string(n.left))
    return found - {None, "lang", "module", "fallback_module", "fallback_ww"}


def default_module(func):
    for n in ast.walk(func):
        if isinstance(n, ast.BoolOp) and isinstance(n.op, ast.Or) and is_module_get(n.values[0]):
            return string(n.values[-1])
        if is_module_get(n) and len(n.args) == 2:
            return string(n.args[1])
    return None


def raises_without_module(func):
    return any(isinstance(n, ast.If) and isinstance(n.test, ast.UnaryOp)
               and isinstance(n.test.op, ast.Not)
               and any(isinstance(s, ast.Raise) and call_name(s.exc) == "ValueError" for s in n.body)
               for n in ast.walk(func))


def factory_facts(files):
    """Factory class name to (sections, default module)."""
    facts = {}
    for rel in files:
        module = tree(rel)
        functions = {n.name: n for n in module.body if isinstance(n, ast.FunctionDef)}
        for cls in module.body:
            if not (isinstance(cls, ast.ClassDef) and re.fullmatch(r"OVOS\w+Factory", cls.name)):
                continue
            methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}
            if "get_class" not in methods:  # builds every plugin, selects no module
                continue
            sections = sections_of(cls)
            for call in ast.walk(cls):
                if (isinstance(call, ast.Call) and call_name(call) in functions
                        and re.fullmatch(r"get_\w*config", call_name(call))):
                    sections |= sections_of(functions[call_name(call)])
            needs_one = any(raises_without_module(methods[m])
                            for m in ("get_class", "create") if m in methods)
            default = None if needs_one else default_module(methods["get_class"])
            facts[cls.name] = (sections, default)
    return facts


def check_factories(params, rows):
    facts = factory_facts(params)
    errors = differ("factories", {code_of(r[0])[0] for r in rows}, set(facts))
    for row in rows:
        name = code_of(row[0])[0]
        if name not in facts:
            continue
        sections, default = facts[name]
        written = None if row[2].startswith("none") else code_of(row[2])[0].strip('"')
        errors += differ(f"{name} section", set(code_of(row[1])), sections)
        if written != default:
            errors.append(f"{name}: default module is {default}, the table has {written}")
    return errors


def is_config_get(node):
    return (isinstance(node, ast.Call) and call_name(node) == "get"
            and ast.unparse(node.func) == "self.config.get")


def config_reads(files):
    """Settings key to the literal defaults that the code gives it."""
    reads = {}
    for rel in files:
        for n in ast.walk(tree(rel)):
            if is_config_get(n):
                defaults = reads.setdefault(string(n.args[0]), set())
                if len(n.args) > 1 and isinstance(n.args[1], ast.Constant):
                    defaults.add(repr(n.args[1].value))
            elif isinstance(n, ast.BoolOp) and isinstance(n.op, ast.Or) \
                    and isinstance(n.values[-1], ast.Constant):
                for value in filter(is_config_get, n.values):
                    reads.setdefault(string(value.args[0]), set()).add(repr(n.values[-1].value))
    return reads


def check_settings(params, rows):
    reads, errors = config_reads(params), []
    for row in rows:
        key = code_of(row[0])[0]
        written = {repr(ast.literal_eval(c)) for c in code_of(row[1])}
        if key not in reads:
            errors.append(f"{' '.join(params)}: no self.config.get of {key}")
        elif written != reads[key]:
            errors.append(f"{key}: default in the code {sorted(reads[key])}, "
                          f"in the table {sorted(written)}")
    return errors


def check_handlers(params, rows):
    real = set()
    for n in ast.walk(class_node(*params[0].split(":"))):
        if isinstance(n, ast.Call) and call_name(n) == "_on":
            handler = n.args[1].attr
            if not handler.endswith("_mouth_events"):
                real.add((re.sub(r"^_on_mouth_", "on_", handler), string(n.args[0])))
    return differ("handlers", first_codes(rows), real)


def check_templates(params, rows):
    for node in class_node(*params[0].split(":")).body:
        if isinstance(node, ast.AnnAssign) and node.target.id == "_TEMPLATE_HANDLERS":
            written = {(name.strip('"'), handler) for name, handler in first_codes(rows)}
            return differ("templates", written, set(ast.literal_eval(node.value).items()))
    return [f"{params[0]} has no _TEMPLATE_HANDLERS"]


def check_attributes(params, rows):
    real = {(n.target.id, ast.literal_eval(n.value))
            for n in class_node(*params[0].split(":")).body
            if isinstance(n, ast.AnnAssign) and n.value}
    written = {(name, ast.literal_eval(value)) for name, value in first_codes(rows)}
    return differ("attributes", written, real)


def fields(cls):
    return [n.target.id for n in cls.body if isinstance(n, ast.AnnAssign)]


def check_dataclass(params, rows):
    real = set(fields(class_node(*params[0].split(":"))))
    return differ("fields", {code_of(r[0])[0] for r in rows}, real)


def check_typeddict(params, rows):
    rel, name = params[0].split(":")
    classes = {n.name: n for n in tree(rel).body if isinstance(n, ast.ClassDef)}
    real, todo = set(), [classes[name]]
    while todo:
        cls = todo.pop()
        required = "yes" if not any(k.arg == "total" and k.value.value is False
                                    for k in cls.keywords) else "no"
        real |= {(field, required) for field in fields(cls)}
        todo += [classes[b.id] for b in cls.bases if getattr(b, "id", "") in classes]
    return differ("fields", {(code_of(r[0])[0], r[1]) for r in rows}, real)


def check_implements(params, rows):
    errors = []
    for row in rows:
        cls = class_node(params[0], code_of(row[0])[0])
        methods = {n.name for n in cls.body if isinstance(n, ast.FunctionDef)}
        abstract = {n.name for n in cls.body if isinstance(n, ast.FunctionDef)
                    and any(ast.unparse(d).endswith("abstractmethod") for d in n.decorator_list)}
        if "except" in row[1]:
            errors += [f"{cls.name} has no concrete method {m}" for m in code_of(row[1])
                       if m not in methods - abstract]
        else:
            errors += [f"{cls.name} has no abstract method {m}" for m in code_of(row[1])[:1]
                       if m not in abstract]
    return errors


def check_source(params, rows):
    real = set()
    for rel in params:
        for n in ast.walk(tree(rel)):
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                real.add(n.name)
            elif string(n) is not None:
                real.add(n.value)
    return [f"{' '.join(params)}: `{item}` is no name or string"
            for row in rows for cell in row for item in code_of(cell)
            if item.strip('"') not in real]


CHECKS = {
    "groups": check_groups,
    "legacy": check_legacy,
    "methods": check_methods,
    "functions": check_functions,
    "factories": check_factories,
    "settings": check_settings,
    "handlers": check_handlers,
    "templates": check_templates,
    "attributes": check_attributes,
    "dataclass": check_dataclass,
    "typeddict": check_typeddict,
    "implements": check_implements,
    "source": check_source,
}


def check_table(kind, params, rows):
    if kind not in CHECKS:
        return [f"unknown check: {kind}"]
    if not rows:
        return [f"check: {kind} has no table"]
    return CHECKS[kind](params, rows)


def check_blocks(text):
    errors = []
    for lang, body in re.findall(r"^```(\w+)\n(.*?)^```", text, re.S | re.M):
        try:
            if lang == "python":
                for node in ast.walk(ast.parse(body)):
                    if isinstance(node, ast.ImportFrom) and node.module.startswith("ovos_plugin_manager"):
                        names = module_names(node.module)
                        errors += [f"{node.module} has no {a.name}" for a in node.names
                                   if names is None or a.name not in names]
            elif lang == "json":
                json.loads(body)
            elif lang == "toml":
                tomllib.loads(body)
        except (SyntaxError, ValueError) as error:
            errors.append(f"{lang} block does not parse: {error}")
    return errors


def check_page(page):
    text = page.read_text(encoding="utf-8")
    lines = text.splitlines()
    errors = check_blocks(text)
    for group in set(re.findall(r"\bopm\.[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*", text)):
        base = group.removesuffix(".config")
        if group not in GROUPS | CONFIG_GROUPS and base not in GROUPS:
            errors.append(f"unknown entry point group {group}")
    errors += [f"{n} entry point groups, the code has {len(GROUPS)}"
               for n in re.findall(r"\b(\d+) entry point groups", text) if int(n) != len(GROUPS)]
    tables = 0
    for i, line in enumerate(lines):
        match = re.fullmatch(r"<!-- check: (\w+)(.*?) -->", line.strip())
        if match:
            tables += 1
            errors += check_table(match[1], match[2].split(), table_after(lines, i))
    return errors, tables


def main():
    docs = ROOT / "docs"
    every = sorted(docs.rglob("*.md"))
    pages = [ROOT / p for p in sys.argv[1:]] or [ROOT / "README.md"] + every
    failures, tables = [], 0
    for page in pages:
        errors, count = check_page(page)
        tables += count
        failures += [f"{page.relative_to(ROOT)}: {e}" for e in errors]
    if not sys.argv[1:]:
        index = (docs / "index.md").read_text(encoding="utf-8")
        failures += [f"docs/index.md does not link {p.relative_to(docs)}" for p in every
                     if p.name != "index.md" and f"({p.relative_to(docs).as_posix()})" not in index]
        listed = set()
        for page in every:
            lines = page.read_text(encoding="utf-8").splitlines()
            for i, line in enumerate(lines):
                if line.strip() == "<!-- check: groups -->":
                    listed |= {code_of(r[0])[0] for r in table_after(lines, i)}
        failures += [f"no page lists the entry point group {g}" for g in sorted(GROUPS - listed)]
    for failure in failures:
        print(failure)
    print(f"pages: {len(pages)}, checked tables: {tables}, differences: {len(failures)}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
