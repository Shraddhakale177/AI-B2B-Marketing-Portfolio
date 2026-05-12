import sys
import os
import json
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from analyzer import parse_analysis, build_analyzer_prompt

VALID_JSON = {
    "seo_keywords": {
        "primary": [{"keyword": "enterprise product costing", "intent": "commercial"}],
        "long_tail": [{"keyword": "best product costing software for manufacturing", "intent": "informational"}],
        "competitor_gap": [{"keyword": "product costing vs should costing", "intent": "informational"}],
    },
    "aeo_questions": {
        "what_is": ["What is enterprise product costing?"],
        "how_to": ["How to implement product costing software in manufacturing?"],
        "best": ["Best enterprise product costing tools for CFOs?"],
    },
    "content_brief": {
        "h1": "Enterprise Product Costing Software for Manufacturing",
        "h2_suggestions": ["What is Product Costing?", "Key Features", "ROI Calculator"],
        "meta_description": "Optimise manufacturing margins with enterprise product costing software. Trusted by leading OEMs.",
    },
}
VALID_RESPONSE = json.dumps(VALID_JSON)


def test_parse_analysis_valid_json():
    result = parse_analysis(VALID_RESPONSE)
    assert "seo_keywords" in result
    assert "aeo_questions" in result
    assert "content_brief" in result


def test_parse_analysis_returns_primary_keywords():
    result = parse_analysis(VALID_RESPONSE)
    primary = result["seo_keywords"]["primary"]
    assert len(primary) >= 1
    assert "keyword" in primary[0]
    assert "intent" in primary[0]


def test_parse_analysis_json_embedded_in_text():
    wrapped = f"Here is the result:\n{VALID_RESPONSE}\nEnd of response."
    result = parse_analysis(wrapped)
    assert "seo_keywords" in result
    assert "error" not in result


def test_parse_analysis_invalid_returns_error_key():
    result = parse_analysis("not valid json at all @@@@")
    assert "error" in result


def test_parse_analysis_empty_string_returns_error():
    result = parse_analysis("")
    assert "error" in result


def test_build_analyzer_prompt_includes_all_inputs():
    prompt = build_analyzer_prompt(
        topic="Enterprise Product Costing",
        industry="Manufacturing",
        persona="CFO",
        language="English",
    )
    assert "Enterprise Product Costing" in prompt
    assert "Manufacturing" in prompt
    assert "CFO" in prompt
    assert "English" in prompt


def test_build_analyzer_prompt_requests_json_structure():
    prompt = build_analyzer_prompt(
        topic="T", industry="I", persona="P", language="English"
    )
    assert "seo_keywords" in prompt
    assert "aeo_questions" in prompt
    assert "content_brief" in prompt
    assert "informational" in prompt
