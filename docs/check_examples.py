#!/usr/bin/env python3
"""Compare the examples and tables in README.md and docs/ with the source.

The script reads source files as text. It imports the standard library only.

Checks on each page:
  - python, json and toml code blocks parse
  - each `from ovos_plugin_manager... import X` names something the module has
  - each `opm.*` string is an entry point group of PluginTypes or PluginConfigTypes
  - a count of entry point groups is the number of members of PluginTypes
  - the index links every page

A comment line before a table selects one more check:
  <!-- check: groups -->               group, discovery function, template class
  <!-- check: legacy -->               old group, group that replaces it
  <!-- check: methods FILE:CLASS -->   first cell is a method signature of CLASS
  <!-- check: functions FILE -->       first cell is a function signature of FILE
  <!-- check: source FILE ... -->      each `code` item of a row occurs in FILE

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


def tree(rel):
    return ast.parse((PKG / rel).read_text(encoding="utf-8"))


def enum_values(name):
    for node in tree("utils/__init__.py").body:
        if isinstance(node, ast.ClassDef) and node.name == name:
            return {n.value.value for n in node.body
                    if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant)}
    raise LookupError(name)


def legacy_groups():
    for node in tree("utils/__init__.py").body:
        if isinstance(node, ast.Assign) and node.targets[0].id == "DEPRECATED_ENTRYPOINTS":
            return ast.literal_eval(node.value)
    raise LookupError("DEPRECATED_ENTRYPOINTS")


GROUPS = enum_values("PluginTypes")
CONFIG_GROUPS = enum_values("PluginConfigTypes")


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


def dotted_exists(ref):
    module, _, name = ref.rpartition(".")
    names = module_names("ovos_plugin_manager." + module)
    return names is not None and name in names


def check_table(kind, params, rows):
    errors = []
    if not rows:
        return [f"check: {kind} has no table"]
    if kind == "groups":
        for row in rows:
            group = code_of(row[0])[0]
            if group not in GROUPS:
                errors.append(f"unknown group {group}")
            for cell in row[1:]:
                errors += [f"{group}: {ref} does not exist" for ref in code_of(cell)
                           if not dotted_exists(ref)]
    elif kind == "legacy":
        written = {code_of(r[0])[0]: code_of(r[1])[0] for r in rows}
        real = legacy_groups()
        errors += [f"legacy {old} -> {new} is not in the code" for old, new in written.items()
                   if real.get(old) != new]
        errors += [f"legacy {old} is not listed" for old in real if old not in written]
    elif kind in ("methods", "functions"):
        if kind == "methods":
            real = class_signatures(*params[0].split(":"))
        else:
            real = function_signatures(params[0])
        errors += [f"{params[0]}: no signature {s}" for r in rows for s in code_of(r[0])
                   if s not in real]
    elif kind == "source":
        text = "".join((PKG / p).read_text(encoding="utf-8") for p in params)
        for row in rows:
            for item in (i for cell in row for i in code_of(cell)):
                bare = item.strip('"')
                if bare not in text:
                    errors.append(f"{' '.join(params)}: `{item}` does not occur")
    else:
        errors.append(f"unknown check: {kind}")
    return errors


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
