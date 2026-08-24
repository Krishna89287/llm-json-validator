from llm_json_validator.validator import extract_json, validate


def test_plain_json_is_valid():
    r = validate('{"ok": true, "count": 3}')
    assert r["valid"] is True
    assert r["data"]["count"] == 3


def test_extracts_from_markdown_fence():
    text = 'Here you go:\n```json\n{"a": 1}\n```\nhope that helps'
    assert extract_json(text).strip() == '{"a": 1}'
    assert validate(text)["data"] == {"a": 1}


def test_repairs_trailing_comma():
    r = validate('{"a": 1, "b": 2,}')
    assert r["valid"] is True
    assert r["data"]["b"] == 2


def test_schema_missing_key():
    r = validate('{"name": "x"}', schema={"name": "string", "age": "number"})
    assert r["valid"] is False
    assert "missing key: age" in r["errors"]


def test_schema_wrong_type():
    r = validate('{"age": "old"}', schema={"age": "number"})
    assert "wrong type for age: expected number" in r["errors"]


def test_bool_is_not_a_number():
    r = validate('{"age": true}', schema={"age": "number"})
    assert r["valid"] is False


def test_not_json_at_all():
    r = validate("sorry, I cannot do that")
    assert r["valid"] is False
    assert r["data"] is None
