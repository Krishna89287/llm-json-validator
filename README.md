# llm-json-validator

> Turn a chatty LLM reply into JSON you can trust, or a clear reason why not

You asked for JSON. The model gave you JSON wrapped in "Sure! Here you go:", inside
a markdown fence, with a trailing comma. This pulls the JSON out, repairs the
common breaks, checks it against a small schema, and tells you plainly whether it
is usable and what is wrong if not.

## What it looks like running

```
$ make demo
valid=True
data={"category": "billing", "priority": 2}
errors=[]
```

The input was `Sure! Here is the JSON:` followed by a fenced object with a trailing
comma. It came back clean and schema-checked.

## How it flows

```mermaid
flowchart LR
    A[LLM reply text] --> B[Extract JSON from fence or text]
    B --> C[Parse]
    C -->|fails| D[Repair common breaks]
    D --> C
    C --> E[Check schema: keys and types]
    E --> F[valid, data, errors]
```

## Getting started

```bash
pip install -r requirements-dev.txt
make demo      # validate a messy reply against a schema
make test      # full test suite
```

```python
from llm_json_validator.validator import validate

result = validate(model_reply, schema={"category": "string", "priority": "number"})
if result["valid"]:
    use(result["data"])
```

## What it handles

Extraction from markdown fences or surrounding prose, trailing-comma repair, and a
lightweight schema check (`string`, `number`, `boolean`, `array`, `object`) that
also refuses to count a boolean as a number. For deeply nested contracts, generate
with the provider's structured-output mode and use this as the safety net.

**Stack:** Python · standard library · LLM guardrails

---

Built by [Krishna Gove](https://github.com/Krishna89287), working on AI and cloud infrastructure in Munich.
