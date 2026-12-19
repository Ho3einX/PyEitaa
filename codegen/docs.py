"""
Writes docs/API_REFERENCE.md: every raw API method with its parameters and
result type, grouped by namespace, read from pyeitaa/tl/schema.json.

    python codegen/docs.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def class_name(method):
    namespace, _, name = method.rpartition(".")
    name = name[0].upper() + name[1:] + "Request"
    return ("functions." + namespace + "." if namespace else "functions.") + name


def param_text(param):
    kind = param["type"]
    optional = "?" in kind
    if optional:
        kind = kind.split("?", 1)[1]
    if kind == "true":
        kind = "bool"
    text = "`%s: %s`" % (param["name"], kind)
    return text + " (optional)" if optional else text


def main():
    with open(os.path.join(ROOT, "pyeitaa", "tl", "schema.json"), encoding="utf-8") as f:
        schema = json.load(f)
    groups = {}
    for method in schema["API"]["methods"]:
        namespace = method["method"].rpartition(".")[0] or "core"
        groups.setdefault(namespace, []).append(method)
    lines = [
        "Raw API reference",
        "=================",
        "",
        "All %d methods of layer %d. Call any of them with `await client(Request(...))`." % (
            len(schema["API"]["methods"]), schema["layer"]),
        "Parameters named `flags` are computed automatically and are not listed.",
        "",
        "```python",
        "from pyeitaa import functions, types",
        "",
        "result = await client(functions.users.GetFullUserRequest(id=types.InputUserSelf()))",
        "```",
        "",
        "Namespaces: " + ", ".join("`%s` (%d)" % (name, len(groups[name])) for name in sorted(groups)),
        "",
    ]
    for namespace in sorted(groups):
        title = "Namespace " + namespace
        lines += [title, "-" * len(title), "", "| Method | Python class | Parameters | Returns |", "|---|---|---|---|"]
        for method in sorted(groups[namespace], key=lambda m: m["method"]):
            params = [p for p in method["params"] if p["type"] != "#"]
            params_text = ", ".join(param_text(p) for p in params) or "none"
            lines.append("| `%s` | `%s` | %s | `%s` |" % (
                method["method"], class_name(method["method"]), params_text, method["type"].replace("|", "/")))
        lines.append("")
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)
    with open(os.path.join(ROOT, "docs", "API_REFERENCE.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("wrote", sum(len(v) for v in groups.values()), "methods")


if __name__ == "__main__":
    main()
