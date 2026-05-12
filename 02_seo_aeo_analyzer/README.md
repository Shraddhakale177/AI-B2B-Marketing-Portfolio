# 🔍 SEO/AEO Keyword Analyzer

Generate a complete keyword strategy — traditional SEO keywords plus AEO (Answer Engine Optimization) questions — for any B2B enterprise topic. Powered by the Claude API.

Built as part of an AI-assisted marketing portfolio demonstrating skills in SEO/AEO strategy, B2B content planning, and AI workflow automation.

---

## What It Does

- Takes a topic, industry, and target persona as input
- Generates 20 structured SEO keywords (primary, long-tail, competitor gap) each with search intent labels
- Generates 15 AEO questions in "What is / How to / Best" format — ready to use as FAQ content or blog H2s
- Produces a content brief: H1, 3 H2 suggestions, and a meta description under 160 characters
- Exports a complete Markdown report for handoff to a copywriter or HubSpot page editor

## What is AEO?

AEO (Answer Engine Optimization) is the practice of optimizing content for how AI-powered search tools — Perplexity, ChatGPT Search, Google AI Overviews — surface direct answers to questions. It differs from traditional SEO in that it targets question-phrased queries rather than keyword rankings. For B2B software companies, AEO is increasingly important as procurement teams and CFOs use AI tools to research solutions.

The FACTON job description explicitly mentions "SEO/AEO-Optimierung" — this tool demonstrates direct awareness of that requirement.

## Tech Stack

- Python 3.11
- Streamlit — web UI
- Anthropic Claude API (`claude-sonnet-4-6`) — keyword generation via structured JSON prompt
- python-dotenv — API key management
- pytest — unit testing

## Setup & Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/[your-username]/AI-B2B-Marketing-Portfolio.git
cd AI-B2B-Marketing-Portfolio
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Add your API key**
```bash
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY
```

**4. Run the app**
```bash
cd 02_seo_aeo_analyzer
streamlit run app.py
```

Opens at `http://localhost:8501`

## Run Tests

```bash
cd 02_seo_aeo_analyzer
pytest tests/ -v
```

## Live Demo

🔗 [Open App on Streamlit Cloud →](https://share.streamlit.io)

## Sample Output

See [`sample_outputs/enterprise_product_costing_en.md`](sample_outputs/enterprise_product_costing_en.md) for a pre-generated FACTON-relevant example.

---

## Interview Talking Points

- **"Why is AEO included?"** — The FACTON job description specifically mentions AEO. Most candidates won't know what it means. This tool proves I do — and that I can build workflows around it.
- **"How does the JSON prompt work?"** — Claude is instructed to return a rigid JSON schema. `analyzer.py` parses it directly, with a robust fallback using `json.JSONDecoder().raw_decode()` if Claude wraps the JSON in prose. This makes the output reliable for downstream use.
- **"How would this fit into a real marketing workflow?"** — The Markdown export could feed directly into a HubSpot blog post draft, a CMS, or a content calendar. The AEO questions become FAQ schema markup candidates. This is a complete handoff document, not just a list.
- **"What would you add?"** — Search volume estimates via the Google Keyword Planner API. Competitor domain gap analysis. A direct HubSpot page creation integration.
