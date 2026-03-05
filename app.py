import os
import tempfile

import streamlit as st
import whisper
from moviepy import VideoFileClip  # type: ignore[import-untyped]

# --- Page Config ---
st.set_page_config(page_title="Video to Audio & Speech to Text", page_icon="🎧", layout="centered")

st.title("🎧 Extract Audio & Transcribe Video")
st.markdown("Upload Video -> Extract MP3 -> AI Speech to Text")

# --- Load Model (Cached for performance) ---
@st.cache_resource(show_spinner="Loading Whisper AI Model...")
def load_whisper_model():
    # 'base' model balances speed and accuracy
    return whisper.load_model("base")

# --- Helper Functions ---
def process_video_to_audio(uploaded_file):
    """Convert uploaded video to a temporary audio file"""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp_video:
        tmp_video.write(uploaded_file.read())
        video_path = tmp_video.name
    
    audio_path = video_path.replace(".mp4", ".mp3")
    
    try:
        with VideoFileClip(video_path) as clip:
            if clip.audio is None:
                return None, "This video has no audio track."
            clip.audio.write_audiofile(audio_path, codec="libmp3lame", logger=None)
        return audio_path, None
    except Exception as e:
        return None, str(e)

# --- User Interface ---
uploaded_file = st.file_uploader("Step 1: Upload Video", type=["mp4", "mov", "avi", "mkv"])

if uploaded_file:
    # 1. Extract Audio Button
    if st.button("① Start Extracting Audio", use_container_width=True):
        with st.spinner("Extracting audio..."):
            audio_file_path, error = process_video_to_audio(uploaded_file)
            if error:
                st.error(f"Extraction failed: {error}")
            else:
                st.session_state["audio_path"] = audio_file_path
                st.success("Audio extracted successfully!")

    # 2. If audio exists, show audio player and transcribe button
    if "audio_path" in st.session_state and os.path.exists(st.session_state["audio_path"]):
        audio_path = st.session_state["audio_path"]
        
        with open(audio_path, "rb") as f:
            st.audio(f.read(), format="audio/mp3")
            st.download_button("Download Extracted MP3", f, file_name="extracted_audio.mp3")

        st.divider()

        # 3. Transcribe Button
        if st.button("② Transcribe Audio to Text", type="primary", use_container_width=True):
            with st.spinner("AI is transcribing, please wait..."):
                try:
                    model = load_whisper_model()
                    # You can specify language="en" if the video is strictly English, 
                    # omitting it allows Whisper to auto-detect the language.
                    result = model.transcribe(audio_path)
                    st.session_state["transcript"] = result["text"]
                except Exception as e:
                    st.error(f"Transcription error: {e}")

    # 4. Show Transcription Result
    if "transcript" in st.session_state:
        st.subheader("📝 Transcription Result")
        st.text_area("Content Preview:", st.session_state["transcript"], height=300)
        st.download_button("Export Text (TXT)", st.session_state["transcript"], file_name="transcript.txt")

# Cleanup Information
st.info("Tip: It is recommended to upload shorter videos. Due to the limited free computational resources of Streamlit Cloud, excessively long videos may cause timeouts or memory overflow.")