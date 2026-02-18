import streamlit as st
import requests

st.set_page_config(page_title="AI Audiobook Creator", layout="wide")

st.sidebar.title("🧭 Workflow Phases")
phase = st.sidebar.radio("Select Phase", [
    "🎙 Voice Setup",
    "📖 Content Processing",
    "🔊 Audio Generation",
    "🚀 Deployment to Podcast App"
])

st.title("AI-Powered Personal Audiobook Creator")

if phase == "🎙 Voice Setup":
    st.header("Phase 1: Voice Setup")
    st.selectbox("Select Voice Model", ["Model A", "Model B", "Model C"])
    st.selectbox("Select Language", ["English", "Spanish", "French"])
    st.slider("Adjust Speed", 0.5, 2.0, 1.0, 0.1)
    st.slider("Adjust Tone", -10, 10, 0)
    if st.button("Save Voice Configuration"):
        st.success("Voice configuration saved!")

elif phase == "📖 Content Processing":
    st.header("Phase 2: Content Processing")
    uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])
    if uploaded_file is not None:
        with st.spinner("Processing PDF..."):
            files = {"file": uploaded_file.getvalue()}
            response = requests.post("http://localhost:8000/upload", files=files)
            if response.ok:
                data = response.json()
                st.subheader("Extracted Chapters:")
                for i, chapter in enumerate(data.get("chapters", []), 1):
                    st.markdown(f"**Chapter {i}:** {chapter}")
                st.subheader("Chapter Summaries:")
                for i, summary in enumerate(data.get("summaries", []), 1):
                    st.markdown(f"**Summary {i}:** {summary}")
            else:
                st.error("Failed to process PDF.")

elif phase == "🔊 Audio Generation":
    st.header("Phase 3: Audio Generation")
    st.write("Convert summaries to audio files.")
    if st.button("Generate Audio"):
        st.info("Audio generation not implemented yet.")

elif phase == "🚀 Deployment to Podcast App":
    st.header("Phase 4: Deployment")
    st.write("Package audio and deploy to podcast platform.")
    if st.button("Deploy Episode"):
        st.info("Deployment not implemented yet.")
