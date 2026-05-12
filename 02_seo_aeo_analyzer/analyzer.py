import json
import re
import anthropic


def build_analyzer_prompt(topic: str, industry: str, persona: str, language: str) -> str:
    return f"""You are an SEO and AEO (Answer Engine Optimization) specialist for B2B enterprise software.

Analyze the topic below and return a keyword strategy as valid JSON only. No prose before or after the JSON.

Topic: {topic}
Industry: {industry}
Target Persona: {persona}
Language: {language}

Return this exact JSON structure:
{{
  "seo_keywords": {{
    "primary": [
      {{"keyword": "...", "intent": "commercial"}}
    ],
    "long_tail": [
      {{"keyword": "...", "intent": "informational"}}
    ],
    "competitor_gap": [
      {{"keyword": "...", "intent": "transactional"}}
    ]
  }},
  "aeo_questions": {{
    "what_is": ["What is ...", "What is ..."],
    "how_to": ["How to ...", "How to ..."],
    "best": ["Best ... for ...", "Best ... for ..."]
  }},
  "content_brief": {{
    "h1": "...",
    "h2_suggestions": ["...", "...", "..."],
    "meta_description": "..."
  }}
}}

Rules — follow exactly:
- primary: exactly 5 keywords
- long_tail: exactly 10 keywords
- competitor_gap: exactly 5 keywords
- what_is: exactly 5 questions
- how_to: exactly 5 questions
- best: exactly 5 questions
- h2_suggestions: exactly 3 headings
- meta_description: under 160 characters
- intent values must be one of: informational, commercial, transactional
- All content in {language}"""


def parse_analysis(response_text: str) -> dict:
    if not response_text.strip():
        return {"error": "Empty response from Claude."}

    try:
        return json.loads(response_text)
    except json.JSONDecodeError:
        pass

    # Find the first valid JSON object in the response
    decoder = json.JSONDecoder()
    text = response_text.strip()
    for i, char in enumerate(text):
        if char == "{":
            try:
                result, _ = decoder.raw_decode(text, i)
                return result
            except json.JSONDecodeError:
                continue

    return {
        "error": "Could not parse structured response. Raw output shown below.",
        "raw": response_text,
    }


def run_analysis(topic: str, industry: str, persona: str, language: str, api_key: str) -> dict:
    if not api_key or not api_key.strip():
        return {"error": "API key is required. Add ANTHROPIC_API_KEY to your .env file."}
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        messages=[
            {"role": "user", "content": build_analyzer_prompt(topic, industry, persona, language)}
        ],
    )
    return parse_analysis(message.content[0].text)
