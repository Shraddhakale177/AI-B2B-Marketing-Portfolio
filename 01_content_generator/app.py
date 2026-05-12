import os
import anthropic
import streamlit as st
from dotenv import load_dotenv
from prompts import build_system_prompt, build_content_prompt, parse_content

load_dotenv()

CONTENT_LABELS = {
    "linkedin": "📌 LinkedIn Post",
    "email": "📧 Email Newsletter",
    "blog": "📝 Blog Outline",
    "youtube": "🎥 YouTube Description",
    "instagram": "📸 Instagram Caption",
}

FACTON_DEFAULTS = {
    "company": "FACTON",
    "product": "Enterprise Product Costing Software",
    "audience": "CFOs and Procurement Teams",
    "goal": "Generate webinar leads",
}

DEMO_CONTENT = {
    "linkedin": """**Are your product costs eating into margins you can't see?**

Most manufacturing companies don't lose money on bad products — they lose it on product costs they never had full visibility into. Inaccurate cost data at the quoting stage, late-stage design changes, and fragmented costing across teams all compound into margin leakage that only shows up at year-end.

FACTON's Enterprise Product Costing Software gives CFOs and Procurement Teams a single source of truth for every cost decision — from first quote to series production.

Join our upcoming webinar: **"From Cost Chaos to Cost Clarity: How Leading Manufacturers Protect Margins"**

✅ Real-world case studies from automotive and industrial manufacturing
✅ Live demo of FACTON EPC Suite
✅ 30-min Q&A with our cost engineering experts

Reserve your spot → [link in bio]

#EnterpriseProductCosting #ManufacturingFinance #CFO #ProcurementStrategy #CostManagement""",

    "email": """Subject: Your Q3 margins called — they need better cost data

Dear [First Name],

You already know that product profitability starts long before production. But when cost data lives in disconnected spreadsheets, ERP exports, and engineering systems, the margin you planned for rarely survives contact with reality.

**The problem isn't your team. It's the tooling.**

FACTON EPC gives CFOs and procurement leaders what they've been missing: a single, integrated platform for enterprise product costing that connects design, sourcing, and finance from the first calculation to the final invoice.

**What you'll walk away with from our webinar:**

- A framework for identifying where cost visibility breaks down in your organisation
- How manufacturers like Vibracoustic and Brose reduced costing cycle time by up to 30%
- A live walkthrough of FACTON EPC's should-costing and design-to-cost modules

[Register for the Webinar →]

Best regards,
The FACTON Team""",

    "blog": """H1: Why CFOs Are Replacing Spreadsheet Costing with Enterprise Product Costing Software in 2026

Intro: Product cost management is the last frontier of digital transformation in manufacturing. Here's why the tools CFOs rely on today are costing them more than they save.

H2: The Hidden Cost of Disconnected Costing Tools
- Spreadsheets can't scale across multi-site manufacturing operations
- Manual consolidation introduces errors at every handoff
- Finance and engineering work from different data — by the time they align, the quote is already out

H2: What Enterprise Product Costing Software Actually Does
- Centralises cost data across design, sourcing, and production in one system
- Enables should-costing: knowing what a product should cost before committing to a supplier
- Integrates with ERP, PLM, and procurement tools to eliminate double-entry

H2: The Business Case: What the Numbers Say
- Up to 30% reduction in costing cycle time (FACTON customer benchmark)
- 1.5% improvement in return on sales through better quoting accuracy
- Faster response to RFQs without sacrificing margin visibility

Conclusion: Ready to see what enterprise product costing looks like in practice? [Register for our live webinar →]""",

    "youtube": """Are your product margins disappearing before production even starts? In this webinar, FACTON's cost engineering experts show CFOs and procurement teams how to close the gap between planned and actual product costs.

**In this session you'll learn:**
- Why spreadsheet-based costing fails at enterprise scale
- How leading manufacturers use should-costing to protect margins from the design stage
- A live walkthrough of FACTON EPC Suite — the platform trusted by Vibracoustic, Brose, and MTU

**Who this is for:** CFOs, VP Finance, Procurement Directors, and Cost Engineers in manufacturing.

🗓️ [Date] · [Time] CET · 45 minutes · Live Q&A included

[Register here → link in description]

#FACTON #EnterpriseProductCosting #ManufacturingFinance #ShouldCosting #CFOtools #ProcurementLeadership""",

    "instagram": """Manufacturing margins aren't lost on the factory floor — they're lost in the costing process. 🏭

FACTON EPC gives CFOs full visibility into every cost decision before it's too late to change it. Join our upcoming webinar and see it live.

Link in bio to register. 👆

#EnterpriseProductCosting #ManufacturingLeadership #CFO #CostManagement #B2BMarketing #FACTON #DigitalManufacturing #ProcurementStrategy""",
}


def generate_content(brief: dict, language: str, api_key: str) -> dict[str, str]:
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4096,
        system=build_system_prompt(),
        messages=[{"role": "user", "content": build_content_prompt(**brief, language=language)}],
    )
    return parse_content(message.content[0].text)


def render_content_section(key: str, text: str, lang: str) -> None:
    label = CONTENT_LABELS[key]
    with st.expander(label, expanded=True):
        st.text_area(
            label="",
            value=text,
            height=180,
            key=f"{lang}_{key}",
            label_visibility="collapsed",
            disabled=True,
        )


def build_download_text(content: dict[str, str]) -> str:
    parts = []
    for key, label in CONTENT_LABELS.items():
        text = content.get(key, "")
        if text:
            parts.append(f"## {label}\n\n{text}\n\n---\n")
    return "\n".join(parts)


def main():
    st.set_page_config(
        page_title="AI B2B Content Generator",
        page_icon="🎯",
        layout="wide",
    )

    st.title("🎯 AI B2B Content Generator")
    st.caption(
        "Generate LinkedIn, Email, Blog, YouTube & Instagram content from a single campaign brief — "
        "powered by Claude · Built for enterprise B2B marketing"
    )
    st.divider()

    api_key = os.getenv("ANTHROPIC_API_KEY", "")

    col_input, col_output = st.columns([1, 1.6], gap="large")

    with col_input:
        st.subheader("Campaign Brief")
        st.info("💡 Pre-filled with a FACTON example. Edit any field to customize.", icon="✏️")

        company = st.text_input("Company Name", value=FACTON_DEFAULTS["company"])
        product = st.text_input("Product / Service", value=FACTON_DEFAULTS["product"])
        audience = st.text_input("Target Audience", value=FACTON_DEFAULTS["audience"])
        goal = st.text_input("Campaign Goal", value=FACTON_DEFAULTS["goal"])
        tone = st.selectbox(
            "Tone of Voice",
            ["Professional", "Conversational", "Authoritative", "Inspirational"],
        )
        languages = st.multiselect(
            "Language(s)",
            ["English", "German"],
            default=["English"],
            help="Select both to generate content in English and German.",
        )

        if not api_key:
            api_key = st.text_input(
                "Anthropic API Key",
                type="password",
                help="Or add ANTHROPIC_API_KEY to a .env file in this directory.",
            )

        st.divider()
        generate = st.button("✨ Generate Content", type="primary", use_container_width=True)
        demo = st.button("🎭 Load Demo Output", use_container_width=True, help="Show a pre-generated FACTON example — no API key needed")

    with col_output:
        st.subheader("Generated Content")

        if demo:
            st.session_state["show_demo"] = True
        if generate:
            st.session_state.pop("show_demo", None)

        if not generate and not st.session_state.get("show_demo"):
            st.markdown(
                """
                **How it works:**
                1. Fill in your campaign brief on the left
                2. Choose one or both languages
                3. Click **Generate Content**
                4. Copy or download each piece

                **Content generated:**
                - 📌 LinkedIn Post (150–250 words)
                - 📧 Email Newsletter (300–400 words + subject line)
                - 📝 Blog Outline (H1, H2s, bullet points)
                - 🎥 YouTube Description (with hashtags)
                - 📸 Instagram Caption (with hashtags)
                """
            )
            return

        if st.session_state.get("show_demo"):
            st.info("🎭 Demo Mode — showing pre-generated FACTON example. Click **Generate Content** with an API key to create custom content.", icon="ℹ️")
            st.tabs(["🇬🇧 English"])
            for key in CONTENT_LABELS:
                render_content_section(key, DEMO_CONTENT[key], "EN")
            st.download_button(
                label="⬇️ Download demo content (.md)",
                data=build_download_text(DEMO_CONTENT),
                file_name="facton_demo_en_content.md",
                mime="text/markdown",
                use_container_width=True,
            )
            return

        missing = [f for f in [company, product, audience, goal] if not f.strip()]
        if missing:
            st.warning("Please fill in all campaign brief fields.")
            return
        if not languages:
            st.warning("Please select at least one language.")
            return
        if not api_key:
            st.error("API key required. Add ANTHROPIC_API_KEY to your .env file or enter it above.")
            return

        brief = {
            "company": company,
            "product": product,
            "audience": audience,
            "goal": goal,
            "tone": tone,
        }

        lang_tabs = st.tabs(["🇬🇧 English" if l == "English" else "🇩🇪 German" for l in languages])

        for tab, lang in zip(lang_tabs, languages):
            with tab:
                with st.spinner(f"Generating {lang} content with Claude..."):
                    try:
                        content = generate_content(brief, lang, api_key)
                        for key in CONTENT_LABELS:
                            text = content.get(key, "")
                            if text:
                                render_content_section(key, text, lang)
                        missing = [CONTENT_LABELS[k] for k in CONTENT_LABELS if not content.get(k)]
                        if missing:
                            st.warning(f"Some sections could not be parsed: {', '.join(missing)}. Try generating again.")

                        st.download_button(
                            label=f"⬇️ Download all {lang} content (.md)",
                            data=build_download_text(content),
                            file_name=f"{company.lower().replace(' ', '_')}_{lang[:2].lower()}_content.md",
                            mime="text/markdown",
                            use_container_width=True,
                        )
                    except anthropic.AuthenticationError:
                        st.error("Invalid API key. Check your ANTHROPIC_API_KEY.")
                    except anthropic.RateLimitError:
                        st.error("Rate limit hit. Wait a moment and try again.")
                    except Exception as e:
                        st.error(f"Generation failed: {e}")
                        if st.button("🔄 Retry", key=f"retry_{lang}"):
                            st.rerun()


if __name__ == "__main__":
    main()
