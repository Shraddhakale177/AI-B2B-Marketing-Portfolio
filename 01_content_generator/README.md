# 🎯 AI B2B Content Generator

Generate LinkedIn posts, email newsletters, blog outlines, YouTube descriptions, and Instagram captions from a single campaign brief — in English and German — powered by the Claude API.

Built as part of an AI-assisted marketing portfolio demonstrating skills in B2B content strategy, AI workflow automation, and bilingual enterprise content creation.

---

## What It Does

- Takes a campaign brief (company, product, audience, goal, tone) as input
- Sends a structured prompt to Claude claude-sonnet-4-6 via the Anthropic API
- Parses the XML-tagged response into 5 distinct content pieces
- Displays results in a clean two-column Streamlit interface with EN/DE tabs
- Exports all content as a downloadable Markdown file

## Why It's Relevant for B2B Marketing

Enterprise B2B marketing teams — especially at software companies like FACTON — need to produce high-quality, consistent content across multiple channels and in multiple languages. This tool demonstrates exactly that: a scalable, AI-assisted content workflow that a marketing team could adopt immediately, reducing content production time from hours to minutes while maintaining strategic alignment to a campaign brief.

The bilingual output (English + German) directly addresses the needs of European B2B companies operating across markets.

## Tech Stack

- Python 3.11
- Streamlit — web UI
- Anthropic Claude API (`claude-sonnet-4-6`) — content generation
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
# Get one at: https://console.anthropic.com
```

**4. Run the app**
```bash
cd 01_content_generator
streamlit run app.py
```

Opens at `http://localhost:8501`

## Run Tests

```bash
cd 01_content_generator
pytest tests/ -v
```

## Live Demo

🔗 [Open App on Streamlit Cloud →](https://share.streamlit.io)
*(Deploy instructions below)*

## Deploy to Streamlit Community Cloud (Free)

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your repo
3. Set main file path to `01_content_generator/app.py`
4. Add `ANTHROPIC_API_KEY` in the Secrets section
5. Click Deploy

## Sample Output

See [`sample_outputs/facton_webinar_en.md`](sample_outputs/facton_webinar_en.md) for a pre-generated example using FACTON's real campaign context.

---

## Interview Talking Points

If asked about this project in an interview:

- **"Why Claude over other AI tools?"** — The FACTON job description explicitly names Claude as a tool the team uses. I built with it to match your stack, not because it was the easiest option.
- **"How does the prompt work?"** — A single system prompt establishes the B2B enterprise persona. The user prompt requests all 5 outputs using XML tags, which the app parses client-side. This keeps the API call count to 1 per language — efficient and cost-controlled.
- **"Why Streamlit?"** — It lets me demonstrate a working, deployable AI workflow without frontend overhead. In a real marketing team, this could be packaged as an internal tool or integrated into a HubSpot workflow.
- **"What would you add next?"** — HubSpot integration to push generated emails directly into a campaign sequence. Or a tone-of-voice fine-tuning layer trained on the company's existing content.
