from __future__ import annotations

import json
import re

_FENCE = re.compile(r"```(?:json)?\s*([\[{].*[\]}])\s*```", re.DOTALL)
_BARE = re.compile(r"([\[{].*[\]}])", re.DOTALL)

_TYPES = {
    "string": str,
    "number": (int, float),
    "boolean": bool,
    "array": list,
    "object": dict,
}


def extract_json(text: str) -> str:
    """Pull the JSON body out of an LLM reply, fenced or bare."""
    m = _FENCE.search(text)
    if m:
        return m.group(1)
    m = _BARE.search(text)
    return m.group(1) if m else text


def _repair(s: str) -> str:
    # Drop trailing commas before a closing bracket, the most common break.
    return re.sub(r",(\s*[}\]])", r"\1", s)


def _type_ok(value, type_name: str) -> bool:
    expected = _TYPES.get(type_name)
    if expected is None:
        return True
    if type_name == "number" and isinstance(value, bool):
        return False  # bool is a subclass of int, do not count it as a number
    return isinstance(value, expected)


def validate(text: str, schema: dict | None = None) -> dict:
    """Parse an LLM reply as JSON, repairing common breaks, and check a schema.

    `schema` maps a key to one of: string, number, boolean, array, object. The
    result has the parsed data, whether it is valid, and a list of errors.
    """
    raw = extract_json(text)
    data = None
    for candidate in (raw, _repair(raw)):
        try:
            data = json.loads(candidate)
            break
        except json.JSONDecodeError:
            continue
    if data is None:
        return {"valid": False, "data": None, "errors": ["output is not valid JSON"]}

    errors: list[str] = []
    if schema:
        if not isinstance(data, dict):
            errors.append("expected a JSON object for schema checking")
        else:
            for key, type_name in schema.items():
                if key not in data:
                    errors.append(f"missing key: {key}")
                elif not _type_ok(data[key], type_name):
                    errors.append(f"wrong type for {key}: expected {type_name}")

    return {"valid": not errors, "data": data, "errors": errors}
