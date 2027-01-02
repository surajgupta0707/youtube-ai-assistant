import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load GEMINI_API_KEY from .env
load_dotenv()

st.set_page_config(page_title="YouTube AI Assistant", page_icon="📺", layout="wide")
st.title("📺 YouTube Video Summarizer")

MODEL = "gemini-helium"
SYSTEM_PROMPT = (
    "You are a helpful YouTube video assistant. Analyze both the spoken audio "
    "and on-screen visuals accurately. Always cite specific moments in MM:SS format."
)

@st.cache_resource
def get_client():
    return genai.Client()

client = get_client()

# Sidebar: URL input & video player
with st.sidebar:
    st.header("Video Input")
    youtube_url = st.text_input(
        "Paste a public YouTube URL:",
        placeholder="https://www.youtube.com/watch?v=...",
    )
    summarize_btn = st.button("Summarize Video", type="primary", use_container_width=True)

    if youtube_url.strip():
        st.divider()
        st.video(youtube_url.strip())

# Main area: Structured summary output
if summarize_btn:
    if not youtube_url.strip():
        st.warning("Please paste a YouTube URL in the sidebar first.")
    else:
        summary_prompt = (
            "Generate a well-structured breakdown of this video:\n"
            "### TL;DR\n"
            "- A concise 3-sentence overview.\n\n"
            "### Key Takeaways\n"
            "- 5 to 7 bullet points with `MM:SS` timestamps.\n\n"
            "### Notable Visuals / Demos\n"
            "- Mention any important slides, code, diagrams, or on-screen actions."
        )

        with st.spinner("Watching and summarizing video..."):
            interaction = client.interactions.create(
                model=MODEL,
                system_instruction=SYSTEM_PROMPT,
                input=[
                    {"type": "video", "uri": youtube_url.strip()},
                    {"type": "text", "text": summary_prompt},
                ],
            )

        st.markdown(interaction.output_text)
else:
    st.info("Paste a public YouTube link in the sidebar and click **Summarize Video** to begin.")