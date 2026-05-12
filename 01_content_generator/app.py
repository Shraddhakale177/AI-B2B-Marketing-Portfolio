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

    with col_output:
        st.subheader("Generated Content")

        if not generate:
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
