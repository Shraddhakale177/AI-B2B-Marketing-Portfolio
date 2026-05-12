import re


def build_system_prompt() -> str:
    return (
        "You are a senior B2B content strategist with 10+ years of experience in enterprise software marketing. "
        "You specialize in content for CFOs, procurement teams, and operations leaders at manufacturing companies. "
        "Your writing is clear, professional, and benefit-driven — never generic or buzzword-heavy. "
        "B2B buyers must justify purchases internally, so every piece of content must include concrete business value: "
        "cost savings, efficiency gains, risk reduction, or competitive advantage."
    )


def build_content_prompt(
    company: str,
    product: str,
    audience: str,
    goal: str,
    tone: str,
    language: str,
) -> str:
    return f"""Create 5 pieces of marketing content for this campaign brief:

Company: {company}
Product/Service: {product}
Target Audience: {audience}
Campaign Goal: {goal}
Tone of Voice: {tone}
Language: {language}

Use these exact XML tags. Do not include any text outside the tags.

<linkedin>
[150-250 word LinkedIn post. Hook in the first line. 2-3 concrete business benefits. CTA matching the campaign goal. 3-5 relevant hashtags at the end.]
</linkedin>

<email>
Subject: [Subject line under 50 characters]

[300-400 word email. Opening paragraph addressing the audience's pain point. Two or three benefit-driven sections with short headings. CTA button text in brackets like [Register Now]. Professional sign-off.]
</email>

<blog>
[Blog outline — no full prose. Exact format:
H1: [Title]
Intro: [2-sentence hook]
H2: [Section 1]
- [Bullet 1]
- [Bullet 2]
- [Bullet 3]
H2: [Section 2]
- [Bullet 1]
- [Bullet 2]
- [Bullet 3]
H2: [Section 3]
- [Bullet 1]
- [Bullet 2]
- [Bullet 3]
Conclusion: [1-sentence CTA]]
</blog>

<youtube>
[150-200 word YouTube description. First 2 lines are the hook visible before "Show more". Body: what viewers will learn. End with CTA and 5 relevant hashtags.]
</youtube>

<instagram>
[50-80 word Instagram caption. Punchy opener. 1-2 value sentences. Strong CTA. 8-10 hashtags on a new line.]
</instagram>"""


def parse_content(response_text: str) -> dict[str, str]:
    tags = ["linkedin", "email", "blog", "youtube", "instagram"]
    result = {}
    for tag in tags:
        pattern = rf"<{tag}>(.*?)</{tag}>"
        match = re.search(pattern, response_text, re.DOTALL)
        result[tag] = match.group(1).strip() if match else ""
    return result
