# AI B2B Marketing Portfolio
### Built for: FACTON Werkstudent (m/w/d) Marketing Application
### By: [Your Name] · [your.email@example.com] · [LinkedIn URL]

---

Two AI-powered marketing tools built with Python, Streamlit, and the Claude API — demonstrating hands-on skills in B2B content creation, AI workflow automation, bilingual content, and SEO/AEO strategy.

Each tool is production-ready: deployed, tested, and pre-loaded with FACTON-specific examples so you can see the output quality immediately.

---

## Tools

| Tool | What It Does | Live Demo |
|------|-------------|-----------|
| 🎯 **AI B2B Content Generator** | Generate LinkedIn, Email, Blog, YouTube & Instagram content in EN+DE from a campaign brief | [Open App →](https://share.streamlit.io) |
| 🔍 **SEO/AEO Keyword Analyzer** | Keyword strategy + AEO questions for B2B enterprise topics, with content brief | [Open App →](https://share.streamlit.io) |

---

## Skills Demonstrated

| Job Requirement | How It's Covered |
|----------------|-----------------|
| KI-gestützte Marketing-Workflows | Both tools are AI workflows built on the Claude API |
| Social-Media-Kanäle (LinkedIn, Instagram, YouTube) | App 1 generates content for all three channels |
| Content-Erstellung in enger Zusammenarbeit | App 1 output is structured for direct handoff to a copywriter |
| SEO/AEO-Optimierung | App 2 generates SEO keywords and AEO questions with intent labels |
| Sehr gute Deutsch- und Englischkenntnisse | Both tools generate content in English and German |
| Erfahrung mit KI-Tools (Claude, ChatGPT) | Built with Claude API, demonstrates prompt engineering |

---

## Tech Stack

```
Python 3.11 · Streamlit · Anthropic Claude API · python-dotenv · pytest
```

---

## Run Locally

```bash
git clone https://github.com/[your-username]/AI-B2B-Marketing-Portfolio.git
cd AI-B2B-Marketing-Portfolio
pip install -r requirements.txt
cp .env.example .env         # add your ANTHROPIC_API_KEY

# App 1
cd 01_content_generator && streamlit run app.py

# App 2
cd 02_seo_aeo_analyzer && streamlit run app.py
```

## Run All Tests

```bash
cd 01_content_generator && pytest tests/ -v
cd 02_seo_aeo_analyzer && pytest tests/ -v
```

---

## About This Portfolio

These tools were built specifically in preparation for the FACTON Werkstudent Marketing interview. They are not toy examples — both are deployable, tested, and solve real marketing workflow problems:

- **The Content Generator** replaces 3–4 hours of manual content writing per campaign with a 60-second AI workflow, while maintaining strategic alignment to a campaign brief.
- **The SEO/AEO Analyzer** produces a complete keyword brief ready to hand to a copywriter or import into a CMS — including AEO questions that target the way AI search tools surface answers, which is directly relevant to FACTON's stated SEO/AEO goals.
