import os
import anthropic
import streamlit as st
from dotenv import load_dotenv
from analyzer import run_analysis

load_dotenv()

INTENT_ICON = {
    "informational": "🔵",
    "commercial": "🟡",
    "transactional": "🟢",
}

FACTON_DEFAULTS = {
    "topic": "Enterprise Product Costing",
    "industry": "Manufacturing Software",
    "persona": "CFO / Procurement Director",
}

DEMO_DATA = {
    "seo_keywords": {
        "primary": [
            {"keyword": "enterprise product costing software", "intent": "commercial"},
            {"keyword": "product cost management platform", "intent": "commercial"},
            {"keyword": "manufacturing cost optimization tool", "intent": "commercial"},
            {"keyword": "should costing software enterprise", "intent": "commercial"},
            {"keyword": "design to cost software manufacturing", "intent": "commercial"},
        ],
        "long_tail": [
            {"keyword": "how does enterprise product costing software work", "intent": "informational"},
            {"keyword": "best product costing software for automotive suppliers", "intent": "informational"},
            {"keyword": "enterprise product costing vs spreadsheet costing", "intent": "informational"},
            {"keyword": "product costing software with ERP integration", "intent": "informational"},
            {"keyword": "how to reduce product cost in manufacturing with software", "intent": "informational"},
            {"keyword": "should costing vs actual costing manufacturing", "intent": "informational"},
            {"keyword": "product cost management for tier 1 automotive", "intent": "informational"},
            {"keyword": "enterprise costing platform for CFOs manufacturing", "intent": "informational"},
            {"keyword": "product profitability software manufacturing industry", "intent": "informational"},
            {"keyword": "cost engineering software for procurement teams", "intent": "informational"},
        ],
        "competitor_gap": [
            {"keyword": "FACTON EPC alternative", "intent": "transactional"},
            {"keyword": "enterprise product costing software pricing", "intent": "transactional"},
            {"keyword": "product costing platform free trial", "intent": "transactional"},
            {"keyword": "should costing tool for procurement RFQ", "intent": "transactional"},
            {"keyword": "product cost management software demo", "intent": "transactional"},
        ],
    },
    "aeo_questions": {
        "what_is": [
            "What is enterprise product costing software?",
            "What is should costing in manufacturing?",
            "What is the difference between product costing and cost accounting?",
            "What is design-to-cost optimization?",
            "What is AEO in B2B software marketing?",
        ],
        "how_to": [
            "How to implement enterprise product costing software in a manufacturing company?",
            "How to reduce product cost using should costing methodology?",
            "How to integrate product costing with ERP systems?",
            "How to use enterprise costing software to improve RFQ accuracy?",
            "How to measure ROI of product cost management software?",
        ],
        "best": [
            "Best enterprise product costing software for automotive manufacturers",
            "Best should costing tools for procurement teams in 2026",
            "Best design-to-cost platforms for tier 1 and tier 2 suppliers",
            "Best product costing software with SAP integration",
            "Best alternatives to spreadsheet-based product costing for CFOs",
        ],
    },
    "content_brief": {
        "h1": "Enterprise Product Costing Software: The Complete Guide for CFOs and Procurement Teams",
        "h2_suggestions": [
            "What is Enterprise Product Costing — and Why Spreadsheets Can't Scale",
            "Key Features of a Modern Product Costing Platform (Should Costing, Design-to-Cost, ERP Integration)",
            "ROI of Enterprise Product Costing Software: What the Numbers Show",
        ],
        "meta_description": "Enterprise product costing software helps manufacturing CFOs achieve full cost visibility — from first quote to production. See how leading OEMs save up to 30% on costing time.",
    },
}


def render_keywords(keywords: list[dict]) -> None:
    for item in keywords:
        intent = item.get("intent", "")
        icon = INTENT_ICON.get(intent, "⚪")
        st.markdown(f"{icon} **{item.get('keyword', '')}** — *{intent}*")


def results_to_markdown(data: dict, topic: str, language: str) -> str:
    seo = data.get("seo_keywords", {})
    aeo = data.get("aeo_questions", {})
    brief = data.get("content_brief", {})

    lines = [f"# SEO/AEO Keyword Report: {topic} ({language})\n"]

    lines.append("## SEO Keywords\n\n### Primary\n")
    for k in seo.get("primary", []):
        lines.append(f"- {k['keyword']} ({k['intent']})")

    lines.append("\n### Long-tail\n")
    for k in seo.get("long_tail", []):
        lines.append(f"- {k['keyword']} ({k['intent']})")

    lines.append("\n### Competitor Gap\n")
    for k in seo.get("competitor_gap", []):
        lines.append(f"- {k['keyword']} ({k['intent']})")

    lines.append("\n## AEO Questions\n\n### What Is...\n")
    for q in aeo.get("what_is", []):
        lines.append(f"- {q}")

    lines.append("\n### How To...\n")
    for q in aeo.get("how_to", []):
        lines.append(f"- {q}")

    lines.append("\n### Best...\n")
    for q in aeo.get("best", []):
        lines.append(f"- {q}")

    lines.append(f"\n## Content Brief\n\n**H1:** {brief.get('h1', '')}\n")
    for h2 in brief.get("h2_suggestions", []):
        lines.append(f"- **H2:** {h2}")

    lines.append(f"\n**Meta Description:** {brief.get('meta_description', '')}")
    return "\n".join(lines)


def render_results(data: dict, topic: str, lang: str) -> None:
    if "error" in data:
        st.error(data["error"])
        if "raw" in data:
            st.code(data["raw"])
        return

    seo = data.get("seo_keywords", {})
    aeo = data.get("aeo_questions", {})
    brief = data.get("content_brief", {})

    with st.expander("📊 SEO Keywords", expanded=True):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("**Primary (5)**")
            render_keywords(seo.get("primary", []))
        with col2:
            st.markdown("**Long-tail (10)**")
            render_keywords(seo.get("long_tail", []))
        with col3:
            st.markdown("**Competitor Gap (5)**")
            render_keywords(seo.get("competitor_gap", []))
        st.caption("🔵 Informational  🟡 Commercial  🟢 Transactional")

    with st.expander("🤖 AEO Questions", expanded=True):
        st.info(
            "AEO (Answer Engine Optimization) — questions phrased the way AI search tools like "
            "Perplexity answer them. Use these as FAQ headings or blog H2s.",
            icon="💡",
        )
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("**What is...**")
            for q in aeo.get("what_is", []):
                st.markdown(f"- {q}")
        with col2:
            st.markdown("**How to...**")
            for q in aeo.get("how_to", []):
                st.markdown(f"- {q}")
        with col3:
            st.markdown("**Best...**")
            for q in aeo.get("best", []):
                st.markdown(f"- {q}")

    with st.expander("📝 Content Brief", expanded=True):
        st.markdown(f"**H1:** {brief.get('h1', '')}")
        st.markdown("**H2 Suggestions:**")
        for h2 in brief.get("h2_suggestions", []):
            st.markdown(f"- {h2}")
        st.markdown(f"**Meta Description:** {brief.get('meta_description', '')}")
        chars = len(brief.get("meta_description", ""))
        color = "green" if chars <= 160 else "red"
        st.caption(f":{color}[{chars}/160 characters]")

    st.download_button(
        label=f"⬇️ Download {lang} Report (.md)",
        data=results_to_markdown(data, topic, lang),
        file_name=f"{topic.lower().replace(' ', '_')}_{lang[:2].lower()}_seo_report.md",
        mime="text/markdown",
        use_container_width=True,
    )


def main():
    st.set_page_config(
        page_title="SEO/AEO Keyword Analyzer",
        page_icon="🔍",
        layout="wide",
    )

    st.title("🔍 SEO/AEO Keyword Analyzer")
    st.caption(
        "Generate SEO keyword strategies and AEO questions optimised for AI search tools — "
        "powered by Claude · Built for B2B enterprise marketing"
    )
    st.divider()

    api_key = os.getenv("ANTHROPIC_API_KEY", "")

    col_input, col_output = st.columns([1, 1.6], gap="large")

    with col_input:
        st.subheader("Analyze a Topic")
        st.info("💡 Pre-filled with a FACTON example. Edit any field to customize.", icon="✏️")

        topic = st.text_input("Topic / Product", value=FACTON_DEFAULTS["topic"])
        industry = st.text_input("Industry", value=FACTON_DEFAULTS["industry"])
        persona = st.text_input("Target Persona", value=FACTON_DEFAULTS["persona"])
        languages = st.multiselect(
            "Language(s)",
            ["English", "German"],
            default=["English"],
            help="Select both to get a bilingual keyword report.",
        )

        if not api_key:
            api_key = st.text_input(
                "Anthropic API Key",
                type="password",
                help="Or add ANTHROPIC_API_KEY to a .env file in this directory.",
            )

        st.divider()
        analyze = st.button("🔍 Analyze Keywords", type="primary", use_container_width=True)
        demo = st.button("🎭 Load Demo Output", use_container_width=True, help="Show a pre-generated FACTON example — no API key needed")

    with col_output:
        st.subheader("Analysis Results")

        if demo:
            st.session_state["show_demo"] = True
        if analyze:
            st.session_state.pop("show_demo", None)

        if not analyze and not st.session_state.get("show_demo"):
            st.markdown(
                """
                **What you get:**
                - 📊 **SEO Keywords** — 20 keywords across primary, long-tail, and competitor gap, each with search intent label
                - 🤖 **AEO Questions** — 15 questions in "What is / How to / Best" format, ready for FAQ pages or blog headings
                - 📝 **Content Brief** — H1, 3 H2 suggestions, and a meta description under 160 characters

                **What is AEO?**
                Answer Engine Optimization targets how AI-powered search tools (Perplexity, ChatGPT Search) surface answers — different from traditional SEO. This tool covers both.
                """
            )
            return

        if st.session_state.get("show_demo"):
            st.info("🎭 Demo Mode — showing pre-generated FACTON example. Click **Analyze Keywords** with an API key to analyze any topic.", icon="ℹ️")
            st.tabs(["🇬🇧 English"])
            render_results(DEMO_DATA, FACTON_DEFAULTS["topic"], "English")
            return

        missing = [f for f in [topic, industry, persona] if not f.strip()]
        if missing:
            st.warning("Please fill in all fields.")
            return
        if not languages:
            st.warning("Please select at least one language.")
            return
        if not api_key:
            st.error("API key required. Add ANTHROPIC_API_KEY to your .env file or enter it above.")
            return

        lang_tabs = st.tabs(["🇬🇧 English" if l == "English" else "🇩🇪 German" for l in languages])

        for tab, lang in zip(lang_tabs, languages):
            with tab:
                with st.spinner(f"Analyzing {lang} keywords with Claude..."):
                    try:
                        data = run_analysis(topic, industry, persona, lang, api_key)
                        render_results(data, topic, lang)
                    except anthropic.AuthenticationError:
                        st.error("Invalid API key. Check your ANTHROPIC_API_KEY.")
                    except anthropic.RateLimitError:
                        st.error("Rate limit hit. Wait a moment and try again.")
                    except Exception as e:
                        st.error(f"Analysis failed: {e}")
                        if st.button("🔄 Retry", key=f"retry_{lang}"):
                            st.rerun()


if __name__ == "__main__":
    main()
