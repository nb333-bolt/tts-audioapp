import io
import datetime
from gtts import gTTS
import streamlit as st

st.set_page_config(page_title="Text-to-Speech Exporter", page_icon="🗣️", layout="centered")

st.title("🗣️ Text-to-Speech Exporter")
st.write("Type or paste text, then export high-quality speech as an MP3 file.")

with st.sidebar:
    st.header("Settings")
    lang = st.selectbox(
        "Language",
        ["en", "en-uk", "en-us", "en-au", "en-in", "es", "fr", "de", "it", "pt", "nl", "sv",
         "no", "da", "fi", "pl", "ru", "tr", "ar", "hi", "id", "ja", "ko", "zh-CN", "zh-TW"],
        index=0
    )
    slow = st.toggle("Slow / Narration Mode", value=False)

default_text = "Hello! This is a sample text-to-speech app built with Streamlit and gTTS."
text = st.text_area("Your text", value=default_text, height=200)

filename = st.text_input("Output filename (without extension)",
    value=f"tts_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}",
)

if st.button("Generate Speech ▶️", type="primary"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        with st.spinner("Generating audio..."):
            lang_map = {"en-uk": "en-GB", "en-us": "en", "en-au": "en", "en-in": "en",
                        "zh-CN": "zh-CN", "zh-TW": "zh-TW"}
            gtts_lang = lang_map.get(lang, lang)

            tts = gTTS(text=text, lang=gtts_lang, slow=slow)
            buf = io.BytesIO()
            tts.write_to_fp(buf)
            buf.seek(0)

            st.success("Done!")
            st.audio(buf, format="audio/mp3")

            safe_name = (filename or "tts_output").strip().replace(" ", "_")
            st.download_button(
                label="⬇️ Download MP3",
                data=buf.getvalue(),
                file_name=f"{safe_name}.mp3",
                mime="audio/mpeg",
            )

st.caption("Built with Streamlit + gTTS")
