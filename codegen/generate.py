"""
Generates pyeitaa/tl/functions, pyeitaa/tl/types and pyeitaa/tl/alltlobjects.py
from pyeitaa/tl/schema.json.

Usage:
    python codegen/generate.py
"""
import json
import keyword
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TL_DIR = os.path.join(ROOT, "pyeitaa", "tl")
FLAGS_MARK = chr(35)
FLAG_RE = re.compile(r"^(\w+)\.(\d+)\?(.+)$")
AUTO_RANDOM = {"random_id"}


def camel(name):
    parts = re.split(r"_+", name)
    result = "".join(p[:1].upper() + p[1:] for p in parts if p)
    return result + "_" if keyword.iskeyword(result) else result


def snake(name):
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    return name.lower()


def py_param(name):
    name = snake(name) if not name.islower() else name
    if keyword.iskeyword(name) or name in ("self", "cls"):
        name = "is_" + name if name == "self" else name + "_"
    return name


def py_hint(tl_type):
    match = FLAG_RE.match(tl_type)
    if match:
        tl_type = match.group(3)
    simple = {"int": "int", "long": "int", "double": "float", "string": "str", "bytes": "bytes",
              "true": "bool", "Bool": "bool", "int128": "bytes", "int256": "bytes"}
    if tl_type in simple:
        return simple[tl_type]
    if tl_type.startswith("Vector<") or tl_type.startswith("vector<"):
        return "list"
    return "'TLObject'"


def split_name(qualname):
    space, _, short = qualname.rpartition(".")
    return space, short


def load():
    with open(os.path.join(TL_DIR, "schema.json"), encoding="utf-8") as handle:
        raw = json.load(handle)
    seen_ids = set()
    constructors, methods = [], []
    for section in ("API", "MTProto"):
        for entry in raw[section]["constructors"]:
            cid = entry["id"] & 0xFFFFFFFF
            if cid in seen_ids:
                continue
            seen_ids.add(cid)
            name = entry.get("predicate") or entry.get("method")
            constructors.append(dict(entry, id=cid, name=name, section=section))
    method_names = set()
    for section in ("API", "MTProto"):
        for entry in raw[section]["methods"]:
            if entry["method"] in method_names:
                continue
            method_names.add(entry["method"])
            methods.append(dict(entry, id=entry["id"] & 0xFFFFFFFF, name=entry["method"], section=section))
    return raw.get("layer", 135), constructors, methods


def class_names(entries, suffix=""):
    used = {}
    result = {}
    for entry in entries:
        space, short = split_name(entry["name"])
        base = camel(short) + suffix
        key = (space, base)
        if key in used:
            prefix = "Mt" if entry["section"] == "MTProto" else "Alt"
            base = prefix + base
            key = (space, base)
            while key in used:
                base = "Alt" + base
                key = (space, base)
        used[key] = entry
        result[id(entry)] = (space, base)
    return result


def render_params(entry):
    rows = []
    for param in entry["params"]:
        rows.append((py_param(param["name"]), param["name"], param["type"]))
    return rows


def render_class(entry, cls_name, base, layer, is_request):
    params = render_params(entry)
    user_params = [p for p in params if p[2] != FLAGS_MARK]
    required = [p for p in user_params if not FLAG_RE.match(p[2]) and not (is_request and p[0] in AUTO_RANDOM)]
    optional = [p for p in user_params if p not in required]
    sig = ["self"]
    sig += ["%s: %s" % (p[0], py_hint(p[2])) for p in required]
    sig += ["%s: %s = None" % (p[0], py_hint(p[2])) for p in optional]
    lines = ["", "", "@register", "class %s(%s):" % (cls_name, base)]
    doc = ["    \"\"\"", "    TL: %s  (0x%08x)" % (entry["name"], entry["id"])]
    if is_request:
        doc.append("    Returns: %s" % entry["type"])
    else:
        doc.append("    Type: %s" % entry["type"])
    if user_params:
        doc.append("")
        for p in user_params:
            doc.append("    %s: %s" % (p[0], p[2]))
    doc.append("    \"\"\"")
    lines += doc
    lines.append("    CONSTRUCTOR_ID = 0x%08x" % entry["id"])
    lines.append("    QUALNAME = %r" % entry["name"])
    lines.append("    _PARAMS = (")
    for p in params:
        if p[2] == FLAGS_MARK:
            lines.append("        (%r, %r, FLAGS_MARK)," % (p[0], p[1]))
        else:
            lines.append("        (%r, %r, %r)," % p)
    lines.append("    )")
    if is_request:
        lines.append("    _RESULT = %r" % entry["type"])
    lines.append("")
    lines.append("    def __init__(%s):" % ", ".join(sig))
    if not user_params:
        lines.append("        pass")
    for p in user_params:
        if is_request and p[0] in AUTO_RANDOM and p[2] == "long":
            lines.append("        self.%s = %s if %s is not None else generate_random_long()" % (p[0], p[0], p[0]))
        elif is_request and p[0] in AUTO_RANDOM and p[2].startswith("Vector"):
            lines.append("        self.%s = %s" % (p[0], p[0]))
        else:
            lines.append("        self.%s = %s" % (p[0], p[0]))
    if is_request and any(p[0] in AUTO_RANDOM and p[2].startswith("Vector") for p in user_params):
        lines.append("        if self.random_id is None and isinstance(getattr(self, 'id', None), list):")
        lines.append("            self.random_id = [generate_random_long() for _ in self.id]")
    return lines


def main():
    layer, constructors, methods = load()
    type_names = class_names(constructors)
    func_names = class_names(methods, suffix="Request")

    type_header = ["\"\"\"Generated from the TL schema (layer %d). Do not edit by hand.\"\"\"" % layer,
                   "from ..tlobject import FLAGS_MARK, TLObject, register"]
    func_header = ["\"\"\"Generated from the TL schema (layer %d). Do not edit by hand.\"\"\"" % layer,
                   "from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register",
                   "from ...helpers import generate_random_long"]

    type_groups, func_groups = {}, {}
    registry = []
    for entry in constructors:
        space, name = type_names[id(entry)]
        type_groups.setdefault(space, []).extend(render_class(entry, name, "TLObject", layer, False))
        registry.append((entry["name"], "types", space, name))
    for entry in methods:
        space, name = func_names[id(entry)]
        func_groups.setdefault(space, []).extend(render_class(entry, name, "TLRequest", layer, True))
        registry.append((entry["name"], "functions", space, name))

    sub_type_header = root_type_header = type_header
    sub_func_header = root_func_header = func_header

    for kind, groups, sub_header, root_header in (("types", type_groups, sub_type_header, root_type_header),
                                                  ("functions", func_groups, sub_func_header, root_func_header)):
        base_dir = os.path.join(TL_DIR, kind)
        if os.path.isdir(base_dir):
            shutil.rmtree(base_dir)
        os.makedirs(base_dir)
        subs = sorted(s for s in groups if s)
        for space in subs:
            with open(os.path.join(base_dir, "%s.py" % space), "w", encoding="utf-8") as handle:
                handle.write("\n".join(sub_header + groups[space]) + "\n")
        root = root_header + groups.get("", [])
        if subs:
            root += ["", "", "from . import %s" % ", ".join(subs)]
        with open(os.path.join(base_dir, "__init__.py"), "w", encoding="utf-8") as handle:
            handle.write("\n".join(root) + "\n")

    out = ["\"\"\"Generated index of every TL object. Do not edit by hand.\"\"\"",
           "import importlib", "", "LAYER = %d" % layer, "", "_INDEX = {"]
    for tl_name, kind, space, name in registry:
        out.append("    %r: (%r, %r, %r)," % (tl_name, kind, space, name))
    out += ["}", "", "_loaded = False", "", "",
            "def load_all():",
            "    global _loaded",
            "    if _loaded:",
            "        return",
            "    for kind in ('types', 'functions'):",
            "        package = importlib.import_module('pyeitaa.tl.' + kind)",
            "        for space in {s for _n, (k, s, _c) in _INDEX.items() if k == kind and s}:",
            "            importlib.import_module('pyeitaa.tl.%s.%s' % (kind, space))",
            "    _loaded = True",
            "", "",
            "def by_qualname(name):",
            "    entry = _INDEX.get(name)",
            "    if entry is None:",
            "        return None",
            "    kind, space, cls = entry",
            "    module = 'pyeitaa.tl.%s' % kind + ('.' + space if space else '')",
            "    return getattr(importlib.import_module(module), cls)",
            ""]
    with open(os.path.join(TL_DIR, "alltlobjects.py"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(out))
    print("types: %d, functions: %d, layer %d" % (len(constructors), len(methods), layer))


if __name__ == "__main__":
    main()
