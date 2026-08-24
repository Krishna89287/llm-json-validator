"""Validate a messy LLM reply against a schema, repairing what it can."""
from __future__ import annotations

import json

from llm_json_validator.validator import validate

# A realistic reply: chatty text, a markdown fence, and a trailing comma.
REPLY = 'Sure! Here is the JSON:\n```json\n{"category": "billing", "priority": 2,}\n```'
SCHEMA = {"category": "string", "priority": "number"}


def main() -> None:
    result = validate(REPLY, schema=SCHEMA)
    print(f"valid={result['valid']}")
    print(f"data={json.dumps(result['data'])}")
    print(f"errors={result['errors']}")


if __name__ == "__main__":
    main()
