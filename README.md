# 🎧 Video Audio Extractor & Transcriber

A Streamlit web application that allows users to upload a video file, extract its audio track into an MP3 file, and use OpenAI's Whisper AI to transcribe the speech into text. 

## ✨ Features

- **Video Upload:** Supports common video formats (`.mp4`, `.mov`, `.avi`, `.mkv`).
- **Audio Extraction:** Uses `moviepy` to seamlessly extract audio tracks from videos and save them as `.mp3` files.
- **Audio Playback & Download:** Listen to the extracted audio directly in the browser or download the MP3 file.
- **AI Transcription:** Integrates OpenAI's `whisper` model to accurately transcribe the extracted audio into text with automatic language detection.
- **Text Export:** Download the final transcription as a plain text (`.txt`) file.

## 🛠️ Prerequisites

Make sure you have Python installed (Python 3.8+ recommended). Additionally, the application requires FFmpeg for `moviepy` and `whisper` to process audio and video files.

### Installing FFmpeg

- **Windows:** Download from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) or use a package manager like `winget install ffmpeg` or `choco install ffmpeg`.
- **macOS:** Install via Homebrew: `brew install ffmpeg`
- **Linux (Ubuntu/Debian):** Install via APT: `sudo apt update && sudo apt install ffmpeg`

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/Extract_Video_Sound.git
   cd Extract_Video_Sound
   ```

2. **Create a virtual environment (Recommended):**
   ```bash
   python -m venv .venv
   
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   *Note: Ensure your `requirements.txt` includes `streamlit`, `openai-whisper`, and `moviepy`.*

## 🎮 Usage

Run the Streamlit application using the following command:

```bash
streamlit run app.py
```

1. Open the provided Local URL (usually `http://localhost:8501`) in your web browser.
2. Upload a video file.
3. Click **"① Start Extracting Audio"** to generate the MP3.
4. Once the audio is generated, click **"② Transcribe Audio to Text"** to run the Whisper model.
5. Preview and download your transcription!

## ⚠️ Notes & Limitations

- **Performance:** The transcription speed depends heavily on your hardware. Running Whisper models locally on a CPU can be slow for long videos. A GPU is highly recommended for faster processing.
- **Model Size:** The app currently uses the Whisper `base` model to balance speed and accuracy. You can modify `app.py` to use other models (`tiny`, `small`, `medium`, `large`) depending on your available resources.
- **Resource Limits:** If deploying to free cloud platforms (like Streamlit Community Cloud), be mindful of memory and timeout limits when uploading large video files.

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).
