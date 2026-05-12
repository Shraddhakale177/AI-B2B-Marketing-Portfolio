import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from prompts import parse_content, build_content_prompt, build_system_prompt


def test_parse_content_extracts_all_sections():
    sample = """
<linkedin>LinkedIn post content here</linkedin>
<email>Email content here</email>
<blog>Blog outline here</blog>
<youtube>YouTube description here</youtube>
<instagram>Instagram caption here</instagram>
"""
    result = parse_content(sample)
    assert result["linkedin"] == "LinkedIn post content here"
    assert result["email"] == "Email content here"
    assert result["blog"] == "Blog outline here"
    assert result["youtube"] == "YouTube description here"
    assert result["instagram"] == "Instagram caption here"


def test_parse_content_handles_missing_tags():
    result = parse_content("<linkedin>Only LinkedIn</linkedin>")
    assert result["linkedin"] == "Only LinkedIn"
    assert result["email"] == ""
    assert result["blog"] == ""
    assert result["youtube"] == ""
    assert result["instagram"] == ""


def test_parse_content_strips_whitespace():
    result = parse_content("<linkedin>\n  Content with whitespace  \n</linkedin>")
    assert result["linkedin"] == "Content with whitespace"


def test_parse_content_handles_multiline_content():
    result = parse_content("<linkedin>Line one\nLine two\nLine three</linkedin>")
    assert "Line one" in result["linkedin"]
    assert "Line three" in result["linkedin"]


def test_build_content_prompt_includes_all_brief_fields():
    prompt = build_content_prompt(
        company="FACTON",
        product="Enterprise Product Costing Software",
        audience="CFOs and Procurement Teams",
        goal="Generate webinar leads",
        tone="Professional",
        language="English",
    )
    assert "FACTON" in prompt
    assert "CFOs and Procurement Teams" in prompt
    assert "Generate webinar leads" in prompt
    assert "Professional" in prompt
    assert "English" in prompt


def test_build_content_prompt_includes_all_xml_tags():
    prompt = build_content_prompt(
        company="X", product="Y", audience="Z", goal="G", tone="T", language="English"
    )
    for tag in ["linkedin", "email", "blog", "youtube", "instagram"]:
        assert f"<{tag}>" in prompt
        assert f"</{tag}>" in prompt


def test_build_system_prompt_returns_non_empty_string():
    result = build_system_prompt()
    assert isinstance(result, str)
    assert len(result) > 100
