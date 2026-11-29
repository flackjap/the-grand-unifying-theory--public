"""Minimal validator for the lab's strict JSON schemas (object/array/string/integer/boolean,
enum, required, additionalProperties:false). Invalid structured output is a failure (R3)."""

from __future__ import annotations

import json
from pathlib import Path

from . import paths

_TYPES = {"object": dict, "array": list, "string": str, "integer": int, "boolean": bool}


KNOWN = {"$schema", "type", "enum", "required", "properties", "additionalProperties", "items"}
MAX_STR = 60_000


def validate(obj, schema: dict, where: str = "$") -> list[str]:
    errs = []
    unknown = set(schema) - KNOWN
    if unknown or (schema.get("type") is not None and schema.get("type") not in _TYPES):
        return [f"{where}: schema uses unsupported keywords/types {sorted(unknown) or schema.get('type')} (fail closed)"]
    if isinstance(obj, str) and len(obj) > MAX_STR:
        return [f"{where}: string longer than {MAX_STR}"]
    t = schema.get("type")
    if t:
        ok = isinstance(obj, _TYPES[t]) and not (t == "integer" and isinstance(obj, bool))
        if not ok:
            return [f"{where}: expected {t}"]
    if "enum" in schema and obj not in schema["enum"]:
        errs.append(f"{where}: {obj!r} not in enum")
    if t == "object":
        props = schema.get("properties", {})
        for k in schema.get("required", []):
            if k not in obj:
                errs.append(f"{where}.{k}: missing")
        if schema.get("additionalProperties") is False:
            errs += [f"{where}.{k}: unexpected" for k in obj if k not in props]
        for k, v in obj.items():
            if k in props:
                errs += validate(v, props[k], f"{where}.{k}")
    elif t == "array" and "items" in schema:
        for i, v in enumerate(obj):
            errs += validate(v, schema["items"], f"{where}[{i}]")
    return errs


def load_schema(name: str) -> dict:
    return json.loads((paths.SCHEMAS / f"{name}.json").read_text())
